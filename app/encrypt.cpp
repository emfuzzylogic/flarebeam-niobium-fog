#include "common.hpp"
#include "ciphertext-ser.h"
#include "cryptocontext-ser.h"
#include "key/key-ser.h"
#include "scheme/ckksrns/ckksrns-ser.h"

using namespace lbcrypto;

int main(int argc, char* argv[]) {
    if (argc < 3) {
        std::cerr << "Usage: flairbeam_encrypt <client_home> <employer_json>" << std::endl;
        return 2;
    }
    std::string clientDir = argv[1];
    std::string empPath = argv[2];

    CryptoContext<DCRTPoly> cc;
    PublicKey<DCRTPoly> pk;
    if (!Serial::DeserializeFromFile(clientDir + "/cc.bin", cc, SerType::BINARY)) return 1;
    if (!Serial::DeserializeFromFile(clientDir + "/pk.bin", pk, SerType::BINARY)) return 1;

    auto inp = flairbeam::load_employer_input(empPath);
    for (size_t i = 0; i < flairbeam::kNumFamilies; ++i) {
        std::vector<double> slots = {
            inp.cohort_a_k[i],
            inp.cohort_b_k[i],
            inp.cohort_a_k[i] - inp.cohort_b_k[i]
        };
        Plaintext pt = cc->MakeCKKSPackedPlaintext(slots);
        pt->SetLength(3);
        Ciphertext<DCRTPoly> ct = cc->Encrypt(pk, pt);
        std::string outPath = clientDir + "/ct_fam_" + std::to_string(i) + ".bin";
        if (!Serial::SerializeToFile(outPath, ct, SerType::BINARY)) return 1;
    }

    std::cout << "flairbeam_encrypt: encrypted 6 job families (12 values) into " << clientDir << std::endl;
    return 0;
}
