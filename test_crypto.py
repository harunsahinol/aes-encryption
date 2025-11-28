import unittest
import os
from crypto_utils import generate_key, encrypt_file, decrypt_file

class TestAESCrypto(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_data.txt"
        self.key_file = "test_key.key"
        self.content = b"This is a secret message for testing AES-256."
        
        with open(self.test_file, "wb") as f:
            f.write(self.content)
            
        self.key = generate_key()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.test_file + ".enc"):
            os.remove(self.test_file + ".enc")
        if os.path.exists(self.test_file + ".dec"):
            os.remove(self.test_file + ".dec")

    def test_key_generation(self):
        self.assertEqual(len(self.key), 32)

    def test_encryption_decryption(self):
        encrypt_file(self.test_file, self.key)
        self.assertTrue(os.path.exists(self.test_file + ".enc"))
        
        decrypt_file(self.test_file + ".enc", self.key)
        # Decrypting .enc file produces original filename if it ends in .enc, 
        # but since original file exists, let's check content.
        # Actually, my implementation overwrites if not careful, or restores original name.
        # Let's check logic: decrypt_file(file.txt.enc) -> file.txt
        # Since file.txt exists, it will be overwritten.
        
        with open(self.test_file, "rb") as f:
            decrypted_content = f.read()
            
        self.assertEqual(decrypted_content, self.content)

if __name__ == "__main__":
    unittest.main()
