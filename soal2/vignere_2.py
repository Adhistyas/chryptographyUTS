import collections
import string
import os
import textwrap

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# ==================================================
# A. VIGENERE CIPHER
# ==================================================

def vigenere_encrypt(plaintext, key):
    key = key.upper()

    if not key or not key.isalpha():
        raise ValueError("Kunci harus berupa huruf A-Z.")

    result = []
    key_index = 0

    for char in plaintext.upper():
        if char in string.ascii_uppercase:
            p = ord(char) - ord("A")
            k = ord(key[key_index % len(key)]) - ord("A")

            encrypted = (p + k) % 26
            result.append(chr(encrypted + ord("A")))

            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def vigenere_decrypt(ciphertext, key):
    key = key.upper()

    if not key or not key.isalpha():
        raise ValueError("Kunci harus berupa huruf A-Z.")

    result = []
    key_index = 0

    for char in ciphertext.upper():
        if char in string.ascii_uppercase:
            c = ord(char) - ord("A")
            k = ord(key[key_index % len(key)]) - ord("A")

            decrypted = (c - k) % 26
            result.append(chr(decrypted + ord("A")))

            key_index += 1
        else:
            result.append(char)

    return "".join(result)


# ==================================================
# ANALISIS FREKUENSI HURUF
# ==================================================

def frequency_analysis(text):
    letters = [
        char for char in text.upper()
        if char in string.ascii_uppercase
    ]

    return collections.Counter(letters)


def show_frequency_comparison(plaintext, ciphertext):

    plain_freq = frequency_analysis(plaintext)
    cipher_freq = frequency_analysis(ciphertext)

    print("\nANALISIS FREKUENSI HURUF")
    print(f"{'Huruf':<8}{'Plaintext':<15}{'Ciphertext':<15}")
    print("-" * 38)

    for letter in string.ascii_uppercase:
        if plain_freq[letter] or cipher_freq[letter]:
            print(
                f"{letter:<8}"
                f"{plain_freq[letter]:<15}"
                f"{cipher_freq[letter]:<15}"
            )

    print("\nLima huruf paling sering pada ciphertext:")

    for letter, count in cipher_freq.most_common(5):
        print(f"{letter}: {count} kali")


# ==================================================
# B. AES-128-GCM
# MENGGUNAKAN LIBRARY CRYPTOGRAPHY
# ==================================================

def aes_gcm_encrypt(plaintext):

    # Membuat key AES sepanjang 128 bit
    key = AESGCM.generate_key(bit_length=128)

    # Membuat nonce acak sepanjang 12 byte
    nonce = os.urandom(12)

    # Memanggil implementasi AES-GCM dari library
    aesgcm = AESGCM(key)

    # Proses enkripsi
    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext.encode("utf-8"),
        None
    )

    return key, nonce, ciphertext


def aes_gcm_decrypt(key, nonce, ciphertext):

    # Membuat objek AES-GCM dengan key yang sama
    aesgcm = AESGCM(key)

    # Proses dekripsi dan verifikasi autentikasi
    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode("utf-8")


# ==================================================
# C. PROGRAM UTAMA
# ==================================================

def print_wrapped(label, text, width=70):
    prefix = f"{label}: "
    wrapped = textwrap.fill(
        str(text),
        width=width,
        initial_indent=prefix,
        subsequent_indent=" " * len(prefix)
    )
    print(wrapped)

def main():

    plaintext = (
        "KEAMANAN DATA SANGAT PENTING DALAM ERA DIGITAL. "
        "ENKRIPSI DIGUNAKAN UNTUK MELINDUNGI INFORMASI DARI AKSES "
        "YANG TIDAK BERWENANG. PESAN RAHASIA HARUS DIJAGA AGAR "
        "TIDAK MUDAH DIBACA OLEH PIHAK LAIN. "
    ) * 3

    # ----------------------------------------------
    # PENGUJIAN VIGENERE CIPHER
    # ----------------------------------------------

    print("=" * 60)
    print("A. VIGENERE CIPHER")
    print("=" * 60)

    vigenere_key = "KUNCI"

    ciphertext_vigenere = vigenere_encrypt(
        plaintext, vigenere_key
    )

    decrypted_vigenere = vigenere_decrypt(
        ciphertext_vigenere, vigenere_key
    )

    print_wrapped("Plaintext        :", plaintext)
    print        ("Key              :", vigenere_key)
    print_wrapped("Ciphertext       :", ciphertext_vigenere)
    print_wrapped("Hasil dekripsi   :", decrypted_vigenere)

    print(
        "Dekripsi berhasil:",
        decrypted_vigenere == plaintext.upper()
    )

    # Analisis frekuensi
    show_frequency_comparison(
        plaintext,
        ciphertext_vigenere
    )

    # ----------------------------------------------
    # PENGUJIAN AES-128-GCM
    # ----------------------------------------------

    print("\n" + "=" * 60)
    print("B. AES-128-GCM")
    print("=" * 60)

    key, nonce, ciphertext_aes = aes_gcm_encrypt(plaintext)

    decrypted_aes = aes_gcm_decrypt(
        key,
        nonce,
        ciphertext_aes
    )

    print_wrapped("Plaintext        :", plaintext)
    print_wrapped("AES Key (hex)    :", key.hex())
    print_wrapped("Nonce (hex)      :", nonce.hex())
    print_wrapped("Ciphertext (hex) :", ciphertext_aes.hex())
    print_wrapped("Hasil dekripsi   :", decrypted_aes)

    print(
        "Dekripsi berhasil:",
        decrypted_aes == plaintext
    )

    print("\nCATATAN:")
    print("- AES-128 menggunakan key sepanjang 128 bit.")
    print("- Nonce GCM pada program ini sepanjang 96 bit.")
    print("- Nonce tidak boleh digunakan ulang dengan key yang sama.")
    print("- Key dan nonce harus disimpan untuk proses dekripsi.")
    print("- Key harus dijaga kerahasiaannya.")


# Menjalankan program utama
if __name__ == "__main__":
    main()
