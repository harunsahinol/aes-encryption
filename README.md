# AES-256 File Encryption Tool

A simple and secure Command Line Interface (CLI) tool for encrypting and decrypting files using the AES-256-GCM algorithm. Built with Python and the `cryptography` library.

## Features

- **AES-256-GCM Encryption**: Uses industry-standard authenticated encryption.
- **Secure Key Generation**: Generates cryptographically strong 256-bit keys.
- **Simple CLI**: Easy-to-use commands for encryption, decryption, and key management.

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd aes-encryption
   ```

2. Create a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Generate a Key
Before encrypting any files, you need a secret key. Keep this key safe!

```bash
python3 main.py generate-key mysecret.key
```

### 2. Encrypt a File
Encrypt a file using your generated key. This will create a new file with the `.enc` extension.

```bash
python3 main.py encrypt data.txt --key mysecret.key
```
Output: `data.txt.enc`

### 3. Decrypt a File
Decrypt an encrypted file to restore the original content.

```bash
python3 main.py decrypt data.txt.enc --key mysecret.key
```
Output: `data.txt` (restored)

### One-Step Key Generation & Encryption
You can also generate a key and encrypt in one go:

```bash
python3 main.py encrypt data.txt --generate-key
```
This will save the key to `file.key` by default (or specify path with `--key`).

## Security Note
- **Key Management**: The security of your data depends entirely on the secrecy of your key. Do not share your key file.
- **Algorithm**: This tool uses AES-256 in GCM (Galois/Counter Mode), which provides both confidentiality and integrity (authenticity).

## License
[MIT License](LICENSE)
