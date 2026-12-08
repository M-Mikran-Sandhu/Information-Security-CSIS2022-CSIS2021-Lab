def caesar_cipher_encryt(text,shift):
    result=""

    for i in range(len(text)):
        char = text[i]
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        else:
            result += chr((ord(char) + shift - 97) % 26 + 97)
    return result

def caesar_cipher_decryt(text,shift):
    return caesar_cipher_encryt(text,-shift)


if __name__ == "__main__":

    shift=4
    original="MuhammadMikran"
    encrypted=caesar_cipher_encryt(original,shift)
    decrypted=caesar_cipher_decryt(encrypted,shift)

    print("Caesar Cipher:", original, "Encrypted:", encrypted, "Decrypted:", decrypted)
