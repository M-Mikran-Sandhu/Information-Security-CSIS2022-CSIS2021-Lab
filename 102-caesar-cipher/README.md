# Program 102: Caesar Cipher

These programs shift letters by a number of places in the alphabet.

## Files

- `task1.py` shifts the example `MuhammadMikran` by 4, then shifts it back to decrypt it.
- `task2.py` shifts lowercase and uppercase examples by 5.

Both scripts use modulo 26 so the shift wraps around the alphabet. The examples use letters; punctuation and numbers are not handled as letters by these simple programs.

## Run

Run these commands from this folder:

```bash
python3 task1.py
python3 task2.py
```

## What I learned

A Caesar cipher changes each letter by a fixed shift. I can decrypt by applying the opposite shift. The `% 26` part wraps the result back to the start of the alphabet.
