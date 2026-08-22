from password_manager import encrypted_password
from cryptography.fernet import Fernet

def generate_key():
    """
    Generates a new encryption key and saves it to a file.
    """
    key = Fernet.generate_key()
    with open("security.key", "wb")as key_file:
        key_file.write(key)
    print("Encryption key generated and saved to security.key")

if __name__ == "__main__":
    generate_key()
    '''
    run this "generate_key" function for the first time
    only otherwise comment it out and run the below code to encrypt the password
    '''
    
    encrypted = input("Enter the password to encrypt: ")
    encrypted = encrypted_password(encrypted)
    '''
    Here you need to replace "your_password_here" with the actual password you want to encrypt 
    '''
    print("Encrypted successfully:", encrypted)