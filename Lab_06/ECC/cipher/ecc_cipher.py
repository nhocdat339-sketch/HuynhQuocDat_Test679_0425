# cipher/ecc_cipher.py
import ecdsa
import os
import base64

# Tạo folder keys nếu chưa có
KEYS_DIR = os.path.join(os.path.dirname(__file__), 'keys')
if not os.path.exists(KEYS_DIR):
    os.makedirs(KEYS_DIR)

class ECCCipher:
    def __init__(self):
        self.sk = None  # Private key
        self.vk = None  # Public key

    def generate_keys(self):
        """Tạo cặp khóa ECC và lưu vào file"""
        try:
            self.sk = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)
            self.vk = self.sk.get_verifying_key()
            
            with open(os.path.join(KEYS_DIR, 'privateKey.pem'), 'wb') as f:
                f.write(self.sk.to_pem())
            with open(os.path.join(KEYS_DIR, 'publicKey.pem'), 'wb') as f:
                f.write(self.vk.to_pem())
                
            return True, "Tạo key pair thành công!"
        except Exception as e:
            return False, f"Lỗi: {str(e)}"

    def load_keys(self):
        """Load khóa từ file"""
        try:
            with open(os.path.join(KEYS_DIR, 'privateKey.pem'), 'rb') as f:
                self.sk = ecdsa.SigningKey.from_pem(f.read())
            with open(os.path.join(KEYS_DIR, 'publicKey.pem'), 'rb') as f:
                self.vk = ecdsa.VerifyingKey.from_pem(f.read())
            return True, "Load key thành công!"
        except FileNotFoundError:
            return False, "Chưa có key! Hãy tạo key trước."
        except Exception as e:
            return False, f"Lỗi: {str(e)}"

    def sign(self, message):
        """Ký số message bằng private key"""
        if self.sk is None:
            success, msg = self.load_keys()
            if not success:
                return False, msg, None
        
        try:
            signature = self.sk.sign(message.encode('utf-8'))
            signature_b64 = base64.b64encode(signature).decode('ascii')
            return True, "Ký số thành công!", signature_b64
        except Exception as e:
            return False, f"Lỗi ký số: {str(e)}", None

    def verify(self, message, signature_b64):
        """Xác thực chữ ký bằng public key"""
        if self.vk is None:
            success, msg = self.load_keys()
            if not success:
                return False, msg
        
        try:
            signature = base64.b64decode(signature_b64.encode('ascii'))
            self.vk.verify(signature, message.encode('utf-8'))
            return True, "✅ Chữ ký HỢP LỆ!"
        except ecdsa.BadSignatureError:
            return False, "❌ Chữ ký KHÔNG hợp lệ!"
        except Exception as e:
            return False, f"Lỗi xác thực: {str(e)}"