"""
Level 3 - Task 2: File Encryption / Decryption
-------------------------------------------------
Encrypts and decrypts text files using two algorithms:
  1. Caesar Cipher  — simple character-shift (educational, not secure)
  2. Fernet         — symmetric AES encryption (cryptographically secure)

Install the cryptography package for Fernet:
    pip install cryptography
"""

import os
import sys

# ── Caesar Cipher ─────────────────────────────────────────────────────────────

def caesar_encrypt(text, shift):
    """
    Shift every alphabetic character in 'text' forward by 'shift' positions.
    Non-alphabetic characters (digits, punctuation, spaces) are left unchanged.
    """
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Wrap around using modulo 26
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(text, shift):
    """Decrypt by shifting backwards (equivalent to shift of 26 - original_shift)."""
    return caesar_encrypt(text, -shift)


# ── Fernet Encryption ─────────────────────────────────────────────────────────

def fernet_generate_key(key_file):
    """
    Generate a new Fernet key and save it to 'key_file'.
    IMPORTANT: keep this file safe — you need it to decrypt!
    """
    from cryptography.fernet import Fernet  # imported here to keep Caesar offline

    key = Fernet.generate_key()
    with open(key_file, "wb") as f:
        f.write(key)
    print(f"🔑 New key saved to: {key_file}")
    return key


def fernet_load_key(key_file):
    """Load an existing Fernet key from 'key_file'."""
    if not os.path.exists(key_file):
        raise FileNotFoundError(f"Key file not found: '{key_file}'")
    with open(key_file, "rb") as f:
        return f.read()


def fernet_encrypt(plaintext_bytes, key):
    """Encrypt bytes using Fernet and return ciphertext bytes."""
    from cryptography.fernet import Fernet
    f = Fernet(key)
    return f.encrypt(plaintext_bytes)


def fernet_decrypt(ciphertext_bytes, key):
    """
    Decrypt Fernet ciphertext.
    Raises InvalidToken if the key is wrong or the data is corrupted.
    """
    from cryptography.fernet import Fernet, InvalidToken
    f = Fernet(key)
    try:
        return f.decrypt(ciphertext_bytes)
    except InvalidToken:
        raise ValueError("Decryption failed: wrong key or corrupted file.")


# ── File I/O helpers ──────────────────────────────────────────────────────────

def read_file_text(path):
    """Read a text file and return its contents as a string."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_file_text(path, content):
    """Write a string to a text file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def read_file_bytes(path):
    """Read a file in binary mode."""
    with open(path, "rb") as f:
        return f.read()


def write_file_bytes(path, data):
    """Write bytes to a file in binary mode."""
    with open(path, "wb") as f:
        f.write(data)


# ── Menu logic ────────────────────────────────────────────────────────────────

def caesar_menu():
    """Sub-menu for Caesar Cipher operations."""
    print("\n--- Caesar Cipher ---")
    action = input("Encrypt or Decrypt? (e/d): ").strip().lower()
    if action not in ("e", "d"):
        print("Invalid choice.")
        return

    input_path = input("Input file path: ").strip()
    if not os.path.isfile(input_path):
        print(f"File not found: '{input_path}'")
        return

    try:
        shift = int(input("Shift value (1-25): ").strip())
    except ValueError:
        print("Invalid shift value.")
        return

    # Build output filename automatically (e.g. file.txt → file_encrypted.txt)
    base, ext = os.path.splitext(input_path)
    suffix = "_encrypted" if action == "e" else "_decrypted"
    output_path = base + suffix + ext

    text = read_file_text(input_path)

    if action == "e":
        result = caesar_encrypt(text, shift)
        write_file_text(output_path, result)
        print(f"✅ Encrypted file saved to: {output_path}")
    else:
        result = caesar_decrypt(text, shift)
        write_file_text(output_path, result)
        print(f"✅ Decrypted file saved to: {output_path}")


def fernet_menu():
    """Sub-menu for Fernet encryption/decryption."""
    print("\n--- Fernet Encryption ---")
    action = input("(e) Encrypt  /  (d) Decrypt  /  (g) Generate key: ").strip().lower()

    key_file = input("Key file path (e.g. secret.key): ").strip()

    if action == "g":
        fernet_generate_key(key_file)
        return

    if action not in ("e", "d"):
        print("Invalid choice.")
        return

    try:
        key = fernet_load_key(key_file)
    except FileNotFoundError as err:
        print(f"Error: {err}")
        return

    input_path = input("Input file path: ").strip()
    if not os.path.isfile(input_path):
        print(f"File not found: '{input_path}'")
        return

    base, ext = os.path.splitext(input_path)

    try:
        if action == "e":
            data = read_file_bytes(input_path)
            encrypted = fernet_encrypt(data, key)
            output_path = base + "_encrypted" + ext
            write_file_bytes(output_path, encrypted)
            print(f"✅ Encrypted file saved to: {output_path}")
        else:
            data = read_file_bytes(input_path)
            decrypted = fernet_decrypt(data, key)
            output_path = base + "_decrypted" + ext
            write_file_bytes(output_path, decrypted)
            print(f"✅ Decrypted file saved to: {output_path}")
    except ValueError as e:
        print(f"❌ Error: {e}")


def main():
    print("===== File Encryption / Decryption Tool =====")

    while True:
        print("\nChoose algorithm:")
        print("  1. Caesar Cipher (simple shift, text files only)")
        print("  2. Fernet AES   (secure, any file type)")
        print("  3. Quit")

        choice = input("Option: ").strip()

        if choice == "1":
            caesar_menu()
        elif choice == "2":
            fernet_menu()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
