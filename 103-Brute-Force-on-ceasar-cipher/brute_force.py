def cipher_brute(text,key):
    result=""
    for char in text:
      if char.isupper():
        result+=chr((ord(char)-key-65)%26+65)
      elif char.islower():
        result+=chr((ord(char)-key-97)%26+97)
      else:
        result+=char
    return result


def cipher_force_ceaser(ciphertext):
    for key in range(1,26):
      resulttext=cipher_brute(ciphertext,key)
      print("KEY: ","%02d"%key , " : ", resulttext)


if __name__ == "__main__":
    secret_message="lipps asvph"
    cipher_force_ceaser(secret_message) 
