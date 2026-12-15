# Program 101: Reverse a String and a File

This lab has two small programs for reversing text.

## Files

- `reverse_str.py` reverses the example string `Hello Alpha` using `s[::-1]`.
- `File_Read.py` reads all the text in `input.txt`, reverses it, and saves it in `output.txt`.
- `input.txt` is the text used by the file program. Running the program replaces `output.txt`.

The file program reverses every character, including spaces and line breaks.

## Run

Run these commands from this folder:

```bash
python3 reverse_str.py
python3 File_Read.py
```

## What I learned

The slice `s[::-1]` gives the characters in reverse order. I can use the same function on text read from a file, then write the result to another file.
