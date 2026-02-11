import sys
from ml_kem_utils import kem_decap, read_hex_file, write_hex_file, resolve_mode


def main() -> None:
    if len(sys.argv) != 4:
        print("使用方式: python decap.py mode key_file ct_file")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(1)

    if sys.argv[1] in {"h", "H"}:
        print("使用方式: python decap.py mode key_file ct_file")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(0)

    mode = sys.argv[1]
    key_file = sys.argv[2]
    ct_file = sys.argv[3]
    resolve_mode(mode)

    secret_key = read_hex_file(key_file)
    ciphertext = read_hex_file(ct_file)
    shared_secret = kem_decap(mode, secret_key, ciphertext)

    write_hex_file("ss.txt", shared_secret)
    print("已產生 ss.txt")


if __name__ == "__main__":
    main()
