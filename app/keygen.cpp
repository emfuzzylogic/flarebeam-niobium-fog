#include "common.hpp"
#include "cryptocontext-ser.h"
#include "key/key-ser.h"
#include "scheme/ckksrns/ckksrns-ser.h"
#include <filesystem>

using namespace lbcrypto;

int main(int argc, char* argv[]) {
    std::string clientDir = (argc > 1) ? argv[1] : "client_home";
    uint32_t ringDim = (argc > 2) ? static_cast<uint32_t>(std::stoul(argv[2])) : 65536;

    std::filesystem::create_directories(clientDir);

    CCParams<CryptoContextCKKSRNS> parameters;
    parameters.SetSecretKeyDist(UNIFORM_TERNARY);
    parameters.SetSecurityLevel(HEStd_NotSet);
    parameters.SetRingDim(ringDim);
    parameters.SetScalingModSize(59);
    parameters.SetFirstModSize(60);
    parameters.SetScalingTechnique(FLEXIBLEAUTO);
    parameters.SetMultiplicativeDepth(1);

    CryptoContext<DCRTPoly> cc = GenCryptoContext(parameters);
    cc->Enable(PKE);
    cc->Enable(KEYSWITCH);
    cc->Enable(LEVELEDSHE);

    auto kp = cc->KeyGen();

    if (!Serial::SerializeToFile(clientDir + "/cc.bin", cc, SerType::BINARY)) return 1;
    if (!Serial::SerializeToFile(clientDir + "/pk.bin", kp.publicKey, SerType::BINARY)) return 1;
    if (!Serial::SerializeToFile(clientDir + "/sk.bin", kp.secretKey, SerType::BINARY)) return 1;

    std::cout << "flairbeam_keygen: ring_dim=" << cc->GetRingDimension()
              << " dir=" << clientDir << " (0 MB eval keys)" << std::endl;
    return 0;
}
