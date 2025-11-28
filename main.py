import argparse
import os
import sys
from crypto_utils import generate_key, load_key, save_key, encrypt_file, decrypt_file

def main():
    parser = argparse.ArgumentParser(description="AES-256 File Encryption/Decryption Tool")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Encrypt command
    encrypt_parser = subparsers.add_parser("encrypt", help="Encrypt a file")
    encrypt_parser.add_argument("file", help="Path to the file to encrypt")
    encrypt_parser.add_argument("--key", help="Path to the key file (default: generates a new key if not provided)")
    encrypt_parser.add_argument("--generate-key", action="store_true", help="Generate a new key and save it")

    # Decrypt command
    decrypt_parser = subparsers.add_parser("decrypt", help="Decrypt a file")
    decrypt_parser.add_argument("file", help="Path to the file to decrypt")
    decrypt_parser.add_argument("--key", required=True, help="Path to the key file")

    # Generate Key command
    key_parser = subparsers.add_parser("generate-key", help="Generate a new key")
    key_parser.add_argument("output", help="Path to save the generated key")

    args = parser.parse_args()

    if args.command == "generate-key":
        key = generate_key()
        save_key(key, args.output)
        print(f"Key generated and saved to {args.output}")

    elif args.command == "encrypt":
        if args.generate_key:
            key = generate_key()
            key_path = "file.key" # Default key name if generating on the fly
            if args.key:
                key_path = args.key
            save_key(key, key_path)
            print(f"Key generated and saved to {key_path}")
        elif args.key:
            if not os.path.exists(args.key):
                print(f"Error: Key file '{args.key}' not found.")
                sys.exit(1)
            key = load_key(args.key)
        else:
            print("Error: You must provide a key file using --key or generate one using --generate-key.")
            sys.exit(1)

        if not os.path.exists(args.file):
            print(f"Error: Input file '{args.file}' not found.")
            sys.exit(1)

        encrypt_file(args.file, key)

    elif args.command == "decrypt":
        if not os.path.exists(args.key):
            print(f"Error: Key file '{args.key}' not found.")
            sys.exit(1)
        
        if not os.path.exists(args.file):
            print(f"Error: Input file '{args.file}' not found.")
            sys.exit(1)

        key = load_key(args.key)
        decrypt_file(args.file, key)

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
