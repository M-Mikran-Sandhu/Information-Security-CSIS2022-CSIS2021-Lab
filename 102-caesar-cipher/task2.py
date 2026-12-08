def cce (text,shift):
    result=""
    for i in range(len(text)):
        char=text[i]
        if char.islower():
           result +=chr((ord(char)+shift-97)%26 + 97)
        else:
           result +=chr((ord(char)+shift-65)%26 + 65)
    return result

if __name__ == "__main__":

    shift=5

    orig1="mikran"
    orig2="MIKRAN"

    enc1= cce(orig1,shift)
    enc2= cce(orig2,shift)

    print("Original 1:", orig1 , "\nOriginal 2:", orig2 , "\nencrypted:" , enc1 , "\nENCRYPTED:" , enc2)




