import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

def generate_key():
    """Generates a random 32-byte (256-bit) key."""
    return os.urandom(32)

def save_key(key, key_path):
    """Saves the key to a file."""
    with open(key_path, 'wb') as f:
        f.write(key)

def load_key(key_path):
    """Loads the key from a file."""
    with open(key_path, 'rb') as f:
        return f.read()

def encrypt_file(file_path, key):
    """
    Encrypts a file using AES-256-GCM.
    The output file format is: nonce + tag + ciphertext
    """
    if len(key) != 32:
        raise ValueError("Key must be 32 bytes for AES-256.")

    nonce = os.urandom(12) # GCM standard nonce size
    cipher = Cipher(algorithms.AES(key), modes.GCM(nonce), backend=default_backend())
    encryptor = cipher.encryptor()

    with open(file_path, 'rb') as f:
        data = f.read()

    ciphertext = encryptor.update(data) + encryptor.finalize()
    tag = encryptor.tag

    output_path = file_path + ".enc"
    with open(output_path, 'wb') as f:
        f.write(nonce)
        f.write(tag)
        f.write(ciphertext)
    
    print(f"File encrypted successfully: {output_path}")

def decrypt_file(file_path, key):
    """
    Decrypts a file using AES-256-GCM.
    Expects the input file format: nonce + tag + ciphertext
    """
    if len(key) != 32:
        raise ValueError("Key must be 32 bytes for AES-256.")

    if not file_path.endswith(".enc"):
        print("Warning: Input file does not have .enc extension.")
        output_path = file_path + ".dec"
    else:
        output_path = file_path[:-4]

    with open(file_path, 'rb') as f:
        nonce = f.read(12)
        tag = f.read(16)
        ciphertext = f.read()

    cipher = Cipher(algorithms.AES(key), modes.GCM(nonce, tag), backend=default_backend())
    decryptor = cipher.decryptor()

    try:
        plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        with open(output_path, 'wb') as f:
            f.write(plaintext)
        print(f"File decrypted successfully: {output_path}")
    except Exception as e:
        print(f"Decryption failed: {e}")
