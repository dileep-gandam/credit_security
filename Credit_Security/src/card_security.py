from cryptography.fernet import Fernet
import hashlib
import secrets

# Generate key once and save securely
KEY = Fernet.generate_key()

cipher = Fernet(KEY)

def encrypt_credit(credit):
    return cipher.encrypt(credit.encode()).decode()

def decrypt_credit(encrypted_credit):
    return cipher.decrypt(encrypted_credit.encode()).decode()

def mask_credit(credit):
    return "*" * 12 + credit[-4:]

def generate_token(credit):
    random_value = secrets.token_hex(8)
    token = hashlib.sha256(
        (credit + random_value).encode()
    ).hexdigest()

    return token[:16]