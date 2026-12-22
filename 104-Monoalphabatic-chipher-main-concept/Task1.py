alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

monoalphabetic = ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Z', 'X', 'C', 'V', 'B', 'N', 'M']

def encrypt(plain_text):
    cipher_text = ''
    for char in plain_text:
        upper_char = char.upper()
        if upper_char in alphabet:
            index = alphabet.index(upper_char)
            encrypted_char = monoalphabetic[index]
            cipher_text += encrypted_char.lower() if char.islower() else encrypted_char            
        else:
            cipher_text += char;
    return cipher_text;

def decrypt(cipher_text):
    plain_text='';
    for char in cipher_text:
        if char.upper() in monoalphabetic:
            index = monoalphabetic.index(char.upper())
            decrypted_char = alphabet[index]
            plain_text += decrypted_char.lower() if char.islower() else decrypted_char
        else:
            plain_text += char
    return plain_text

if __name__ == "__main__":
    text = "Mikran Alpha"
    encrypted_text = encrypt(text)
    print(encrypted_text)
    print(decrypt(encrypted_text))