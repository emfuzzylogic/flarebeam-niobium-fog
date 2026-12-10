#include "common.hpp"
#include "niobium/compiler.h"
#include "ciphertext-ser.h"
#include "cryptocontext-ser.h"
#include "key/key-ser.h"
#include "scheme/ckksrns/ckksrns-ser.h"
#include <filesystem>

using namespace lbcrypto;

int main(int argc, char* argv[]) {
    bool cpuMode = false;
    std::string serverDir = "server_home";
    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--cpu") cpuMode = true;
        else if (arg.rfind("--", 0) != 0) serverDir = arg;
    }

    // Security Gate: server MUST refuse to start if secret key is present.
    if (std::filesystem::exists(serverDir + "/sk.bin")) {
        std::cerr << "[FATAL] Security violation: sk.bin found in server_home (" << serverDir << "). Aborting." << std::endl;
        return 1;
    }

    CryptoContext<DCRTPoly> cc;
    if (!Serial::DeserializeFromFile(serverDir + "/cc.bin", cc, SerType::BINARY)) {
        std::cerr << "Failed to load cc.bin" << std::endl;
        return 1;
    }

    std::array<Ciphertext<DCRTPoly>, flairbeam::kNumFamilies> ct_fam;
    for (size_t i = 0; i < flairbeam::kNumFamilies; ++i) {
        std::string ctPath = serverDir + "/ct_fam_" + std::to_string(i) + ".bin";
        if (!Serial::DeserializeFromFile(ctPath, ct_fam[i], SerType::BINARY)) {
            std::cerr << "Failed to load " << ctPath << std::endl;
            return 1;
        }
    }

    auto model = flairbeam::load_server_model(serverDir + "/model_server_only.json");
    std::array<Plaintext, flairbeam::kNumFamilies> pt_scale;
    for (size_t i = 0; i < flairbeam::kNumFamilies; ++i) {
        double s = model.weight[i] / model.benchmark_k[i];
        pt_scale[i] = cc->MakeCKKSPackedPlaintext(std::vector<double>{s, s, s});
    }
    Plaintext pt_bias = cc->MakeCKKSPackedPlaintext(std::vector<double>{-1.0, -1.0, 0.0});

    if (cpuMode) {
        auto ct_out = flairbeam::run_circuit(cc, ct_fam, pt_scale, pt_bias);
        if (!Serial::SerializeToFile(serverDir + "/ct_result.bin", ct_out, SerType::BINARY)) return 1;
        std::cout << "flairbeam_server (--cpu): wrote ct_result.bin" << std::endl;
        return 0;
    }

    niobium::compiler().init(argc, argv);
    niobium::compiler().set_program_info("flairbeam_server", "1.0", "FlairBeam Keyless Depth-1 CKKS");
    niobium::compiler().set_build_info(__FILE__, __LINE__, __TIMESTAMP__);

    niobium::Compiler::CacheParameters params;
    params.push_back({"workload", "flairbeam_v1"});
    niobium::compiler().cache_parameters(params);

    niobium::compiler().capture_crypto_context(cc);
    for (size_t i = 0; i < flairbeam::kNumFamilies; ++i) {
        niobium::compiler().tag_input("ct_fam_" + std::to_string(i), ct_fam[i]);
        niobium::compiler().tag_input("pt_scale_" + std::to_string(i), pt_scale[i]);
    }
    niobium::compiler().tag_input("pt_bias", pt_bias);

    if (!niobium::compiler().is_cache_valid()) {
        const bool hollow = niobium::compiler().is_hollow_mode();
        niobium::compiler().enable_hollow_mode(hollow);
        niobium::compiler().start();
        auto ct_out = flairbeam::run_circuit(cc, ct_fam, pt_scale, pt_bias);
        niobium::compiler().probe("output_cipher", ct_out);
        niobium::compiler().stop();
        niobium::compiler().enable_hollow_mode(false);
    }

    if (!niobium::compiler().replay()) {
        std::cerr << "[ERROR] Replay failed" << std::endl;
        return 1;
    }

    Ciphertext<DCRTPoly> ct_result;
    if (!niobium::compiler().result(cc, "output_cipher", ct_result)) {
        std::cerr << "[ERROR] Could not retrieve output_cipher probe" << std::endl;
        return 1;
    }
    if (!Serial::SerializeToFile(serverDir + "/ct_result.bin", ct_result, SerType::BINARY)) return 1;
    std::cout << "flairbeam_server (replay): wrote ct_result.bin" << std::endl;
    return 0;
}
