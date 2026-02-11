import sys
from typing import Tuple
# 這個模組提供了 ML-KEM 的 keygen、encap、decap 功能，並且支援 pqcrypto 與 liboqs-python 兩種實作。
# user 可以透過 resolve_mode 函式來選擇使用哪一種實作，並且 kem_keygen、kem_encap、kem_decap 函式會根據選擇的實作來執行對應的操作。
# 引入 PQCrypto 的 ML-KEM 模組，如果可用的話，否則嘗試引入 liboqs-python。


MODE_MAP = {
    "1": "ML-KEM-512",
    "2": "ML-KEM-768",
    "3": "ML-KEM-1024",
}


def resolve_mode(mode: str) -> str:
    if mode not in MODE_MAP:
        print("請輸入(1,2,3) ->(ML-KEM512, ML-KEM768, ML-KEM1024)")
        sys.exit(1)
    return MODE_MAP[mode]


def _get_kem_impl(mode: str):
    name = resolve_mode(mode)

    # Prefer pqcrypto's ML-KEM modules if available.
    try:
        if name == "ML-KEM-512":
            from pqcrypto.kem import ml_kem_512

            return ml_kem_512
        if name == "ML-KEM-768":
            from pqcrypto.kem import ml_kem_768

            return ml_kem_768
        if name == "ML-KEM-1024":
            from pqcrypto.kem import ml_kem_1024

            return ml_kem_1024
    except Exception:
        pass

    # Fallback to liboqs-python if available.
    try:
        import oqs

        return oqs, name
    except Exception as exc:
        raise RuntimeError(
            "無法載入 ML-KEM 套件。請安裝 pqcrypto 或 liboqs-python。"
        ) from exc


def kem_keygen(mode: str) -> Tuple[bytes, bytes]:
    impl = _get_kem_impl(mode)
    if isinstance(impl, tuple):
        oqs, name = impl
        with oqs.KeyEncapsulation(name) as kem:
            public_key = kem.generate_keypair()
            secret_key = kem.export_secret_key()
        return public_key, secret_key

    public_key, secret_key = impl.generate_keypair()
    return public_key, secret_key


def kem_encap(mode: str, public_key: bytes) -> Tuple[bytes, bytes]:
    impl = _get_kem_impl(mode)
    if isinstance(impl, tuple):
        oqs, name = impl
        with oqs.KeyEncapsulation(name) as kem:
            ciphertext, shared_secret = kem.encap_secret(public_key)
        return ciphertext, shared_secret

    ciphertext, shared_secret = impl.encrypt(public_key)
    return ciphertext, shared_secret


def kem_decap(mode: str, secret_key: bytes, ciphertext: bytes) -> bytes:
    impl = _get_kem_impl(mode)
    if isinstance(impl, tuple):
        oqs, name = impl
        with oqs.KeyEncapsulation(name) as kem:
            kem.import_secret_key(secret_key)
            shared_secret = kem.decap_secret(ciphertext)
        return shared_secret

    shared_secret = impl.decrypt(secret_key, ciphertext)
    return shared_secret


def write_hex_file(path: str, data: bytes) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(data.hex().upper())


def read_hex_file(path: str) -> bytes:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip().replace("\n", "").replace("\r", "").replace(" ", "")
    return bytes.fromhex(text)
