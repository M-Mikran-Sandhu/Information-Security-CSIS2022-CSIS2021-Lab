def cb(text,key):
    result=""
    for char in text:
      if char.isupper():
        result+=chr((ord(char)-key-65)%26+65)
      elif char.islower():
        result+=chr((ord(char)-key-97)%26+97)
      else:
        result+=char
    return result

def cfc(ctext):
    print("\n----Possile Encryptions----\n")
    for key in range(1,26):
      rstext=cb(ctext,key)
      print("KEY: ","%02d"% key ," : ",rstext)

if __name__ == "__main__":
    text1="Dwwdfn Dw Gdzq"
    text2="Tlla Tl Avupnoa"

    cfc(text1)
    cfc(text2)
