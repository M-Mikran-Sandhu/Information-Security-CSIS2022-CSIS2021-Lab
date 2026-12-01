def reverse_str(s):
  return s[::-1]

def reverse_io_file(i_file,o_file):
   with open(i_file,'r') as file:
        contant=file.read()
   reverse_contant=reverse_str(contant)

   with open(o_file,'w') as file:
        file.write(reverse_contant)


if __name__ == "__main__":
  reverse_io_file('input.txt','output.txt')
  print("Done. Reversed text saved as output.txt")
