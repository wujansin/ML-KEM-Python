import sys
from ml_kem_utils import kem_encap, read_hex_file, write_hex_file, resolve_mode


def main() -> None:
    if len(sys.argv) != 3:
        print("使用方式: python encap.py mode key_file")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(1)

    if sys.argv[1] in {"h", "H"}:
        print("使用方式: python encap.py mode key_file")
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(0)

    mode = sys.argv[1]
    key_file = sys.argv[2]
    resolve_mode(mode)

    public_key = read_hex_file(key_file)
    ciphertext, shared_secret = kem_encap(mode, public_key)

    write_hex_file("ct.txt", ciphertext)
    write_hex_file("sm.txt", shared_secret)
    print("已產生 ct.txt 與 sm.txt")


if __name__ == "__main__":
    main()
