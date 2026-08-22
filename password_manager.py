from cryptography.fernet import Fernet

class fakepass(str):
    def __str__(self):
        return '*' * len(self)  # Return a string of asterisks with the same length as the password
    def __repr__(self):
        return '*' * len(self)  # Return a string of asterisks with the same length as the password


def get_key():
    
    """
    Loads the encryption key from the file.
    """
    return open("security.key", "rb").read()

def encrypted_password(password):
    """
    Encrypts the given password using the loaded encryption key.
    """
    key = get_key()
    fernet = Fernet(key)
    encrypted_password = fernet.encrypt(password.encode())
    return encrypted_password  

def decrypt_password(encrypted_password):
    """
    Decrypts the given encrypted password using the loaded encryption key.
    """
    key = get_key()
    fernet = Fernet(key)
    decrypted_password = fernet.decrypt(encrypted_password).decode()  
    return fakepass(decrypted_password)

def get_password():
    """
    Prompts the user to enter a password and returns it as a fakepass object.
    """
    password =  #enter the key generated in in the key_generator.py file
    return decrypt_password(password)