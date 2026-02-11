import sys
from ml_kem_utils import kem_keygen, write_hex_file, resolve_mode


def main() -> None:
    if len(sys.argv) != 2:
        print("使用方式: python keygen.py mode")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(1)

    if sys.argv[1] in {"h", "H"}:
        print("使用方式: python keygen.py mode")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(0)

    mode = sys.argv[1]
    resolve_mode(mode)

    public_key, secret_key = kem_keygen(mode)
    write_hex_file("pub_key.txt", public_key)
    write_hex_file("sec_key.txt", secret_key)
    print("已產生 pub_key.txt 與 sec_key.txt")


if __name__ == "__main__":
    main()
