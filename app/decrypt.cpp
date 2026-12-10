#include "common.hpp"
#include "ciphertext-ser.h"
#include "cryptocontext-ser.h"
#include "key/key-ser.h"
#include "scheme/ckksrns/ckksrns-ser.h"
#include <iomanip>

using namespace lbcrypto;

int main(int argc, char* argv[]) {
    if (argc < 3) {
        std::cerr << "Usage: flairbeam_decrypt <client_home> <ct_result_path> [out_json]" << std::endl;
        return 2;
    }
    std::string clientDir = argv[1];
    std::string ctPath = argv[2];
    std::string outJson = (argc > 3) ? argv[3] : "";

    CryptoContext<DCRTPoly> cc;
    PrivateKey<DCRTPoly> sk;
    Ciphertext<DCRTPoly> ct_result;

    if (!Serial::DeserializeFromFile(clientDir + "/cc.bin", cc, SerType::BINARY)) return 1;
    if (!Serial::DeserializeFromFile(clientDir + "/sk.bin", sk, SerType::BINARY)) return 1;
    if (!Serial::DeserializeFromFile(ctPath, ct_result, SerType::BINARY)) return 1;

    Plaintext pt;
    cc->Decrypt(sk, ct_result, &pt);
    pt->SetLength(3);
    auto vals = pt->GetRealPackedValue();

    double score_a = vals[0];
    double score_b = vals[1];
    double gap = vals[2];
    std::string band = flairbeam::classify_band(gap);

    std::ostringstream oss;
    oss << std::fixed << std::setprecision(8)
        << "{\"score_a\": " << score_a
        << ", \"score_b\": " << score_b
        << ", \"gap_delta\": " << gap
        << ", \"band\": \"" << band << "\"}";

    std::cout << oss.str() << std::endl;
    if (!outJson.empty()) {
        std::ofstream ofs(outJson);
        ofs << oss.str() << std::endl;
    }
    return 0;
}
