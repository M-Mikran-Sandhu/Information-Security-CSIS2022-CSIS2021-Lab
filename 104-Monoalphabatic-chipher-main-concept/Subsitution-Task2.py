plain_alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

cipher_alpha= plain_alpha[::-1]

encrypt_dict= dict(zip(plain_alpha,cipher_alpha))

decrypt_dict= dict(zip(cipher_alpha,plain_alpha))

def substitute(text,mapping):
    result = '';
    for ch in text.upper():
        result+=mapping.get(ch,ch)
    return result

if __name__ == "__main__":
    text = "ALPHA SOLUTIONS"
    encrypted_text = substitute(text,encrypt_dict)
    print(encrypted_text)
    decrypted_text = substitute(encrypted_text,decrypt_dict)
    print(decrypted_text)