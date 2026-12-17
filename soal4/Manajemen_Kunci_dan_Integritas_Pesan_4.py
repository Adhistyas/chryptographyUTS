
"""
IMPLEMENTASI PENURUNAN KUNCI DAN PERLINDUNGAN INTEGRITAS PESAN

"""

import os
from getpass import getpass
from dataclasses import dataclass

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# =======================================================
# A. PARAMETER KEAMANAN
# =======================================================

SALT_LENGTH = 16
NONCE_LENGTH = 12
KEY_LENGTH = 16  # 16 byte = AES-128
PBKDF2_ITERATIONS = 600_000


@dataclass
class EncryptedMessage:
    salt: bytes
    nonce: bytes
    ciphertext: bytes
    iterations: int


# =======================================================
# B. PENURUNAN KUNCI DENGAN PBKDF2
# =======================================================

def derive_key(password, salt, iterations=PBKDF2_ITERATIONS):

    if not password:
        raise ValueError("Password tidak boleh kosong.")

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_LENGTH,
        salt=salt,
        iterations=iterations
    )

    return kdf.derive(password.encode("utf-8"))


# =======================================================
# C. PROSES ENKRIPSI AES-128-GCM
# =======================================================

def encrypt_message(plaintext, password):

    salt = os.urandom(SALT_LENGTH)
    nonce = os.urandom(NONCE_LENGTH)

    key = derive_key(password, salt)

    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext.encode("utf-8"),
        None
    )

    return EncryptedMessage(
        salt=salt,
        nonce=nonce,
        ciphertext=ciphertext,
        iterations=PBKDF2_ITERATIONS
    )


# =======================================================
# D. DEKRIPSI DAN VERIFIKASI INTEGRITAS
# =======================================================

def decrypt_message(encrypted, password):

    key = derive_key(
        password,
        encrypted.salt,
        encrypted.iterations
    )

    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(
        encrypted.nonce,
        encrypted.ciphertext,
        None
    )

    return plaintext.decode("utf-8")


# =======================================================
# E. PENGUJIAN PESAN YANG DIMODIFIKASI
# =======================================================

def test_tampered_message(encrypted, password):

    modified = bytearray(encrypted.ciphertext)

    # Mengubah satu bit pada ciphertext
    modified[0] ^= 1

    tampered = EncryptedMessage(
        salt=encrypted.salt,
        nonce=encrypted.nonce,
        ciphertext=bytes(modified),
        iterations=encrypted.iterations
    )

    try:
        decrypt_message(tampered, password)
        return False

    except InvalidTag:
        return True


# =======================================================
# F. ROTASI KUNCI / PERGANTIAN PASSWORD
# =======================================================

def rotate_password(encrypted, old_password, new_password):

    # Dekripsi menggunakan password lama
    plaintext = decrypt_message(encrypted, old_password)

    # Enkripsi ulang menggunakan password baru
    new_encrypted = encrypt_message(plaintext, new_password)

    return new_encrypted


# =======================================================
# G. PROGRAM UTAMA
# =======================================================

def main():

    print("=" * 55)
    print("PBKDF2-HMAC-SHA256 DAN AES-128-GCM")
    print("=" * 55)

    # Password tidak ditampilkan saat diketik
    password = getpass("Masukkan password: ")

    if not password:
        print("Password tidak boleh kosong.")
        return

    plaintext = input("Masukkan pesan: ")

    if not plaintext:
        print("Pesan tidak boleh kosong.")
        return

    # Proses enkripsi
    encrypted = encrypt_message(plaintext, password)

    print("\n--- HASIL ENKRIPSI ---")
    print("KDF              : PBKDF2-HMAC-SHA256")
    print("Jumlah iterasi   :", encrypted.iterations)
    print("Algoritma        : AES-128-GCM")
    print("Salt             :", encrypted.salt.hex())
    print("Nonce            :", encrypted.nonce.hex())
    print("Ciphertext + Tag :", encrypted.ciphertext.hex())

    # Proses dekripsi
    print("\n--- PENGUJIAN DEKRIPSI ---")

    try:
        decrypted = decrypt_message(encrypted, password)

        print("Hasil dekripsi   :", decrypted)
        print("Pesan cocok      :", decrypted == plaintext)

    except InvalidTag:
        print("Autentikasi gagal. Pesan tidak valid.")

    # Pengujian integritas
    print("\n--- PENGUJIAN INTEGRITAS ---")

    result = test_tampered_message(encrypted, password)

    print("Pesan dimodifikasi ditolak:", result)

    if result:
        print("HASIL: Pengujian integritas berhasil.")
    else:
        print("HASIL: Pengujian integritas gagal.")

    # Pengujian rotasi password
    print("\n--- PENGUJIAN ROTASI KUNCI ---")

    new_password = getpass("Masukkan password baru: ")

    if not new_password:
        print("Password baru tidak boleh kosong.")
        return

    rotated = rotate_password(
        encrypted,
        password,
        new_password
    )

    try:
        rotated_result = decrypt_message(rotated, new_password)

        print("Rotasi kunci berhasil:", rotated_result == plaintext)

    except InvalidTag:
        print("Rotasi kunci gagal.")


if __name__ == "__main__":
    main()
