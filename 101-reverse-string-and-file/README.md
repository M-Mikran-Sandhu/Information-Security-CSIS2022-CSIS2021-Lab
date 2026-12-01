# Program 101: Reverse a String and a File

> Lab 1, Information Security (CSIS2022 + CSIS2021 Lab), written by Muhammad Mikran.

## What it does

Reverses a string, and reverses the whole contents of a text file.

- `reverse_str.py` reverses the string "Hello Alpha" with Python slicing (`s[::-1]`) and prints the original and the reversed string.
- `File_Read.py` reads `input.txt`, reverses its whole contents with the same `reverse_str` function, and writes the result to `output.txt`.

`input.txt` contains:

```
HELLO ALPHA
Mikran here
```

`output.txt` contains the reversed file, character by character, including the line breaks:

```
ereh narkiM
AHPLA OLLEH
```

## Concepts used

- String reversal with slicing (`s[::-1]`)
- A reusable function, `reverse_str(s)`, used by both programs
- Reading a whole text file with `open(i_file, 'r')` and `file.read()`
- Writing a text file with `open(o_file, 'w')` and `file.write()`
- The `if __name__ == "__main__":` guard

## Sample run

```
$ python3 reverse_str.py
Original String:  Hello Alpha
Reversed String:  ahplA olleH

$ python3 File_Read.py
Done. Reversed text saved as output.txt
```

## How to run

```
cd 101-reverse-string-and-file
python3 reverse_str.py
python3 File_Read.py
```

## What I learned

Reversing a string in Python is one slice, `s[::-1]`. Reversing a whole file is the same idea applied to the text read from the file, so the line breaks reverse too, which is why `output.txt` starts with blank lines.
