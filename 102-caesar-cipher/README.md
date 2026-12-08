# Program 102: Caesar Cipher

> Lab 2, Information Security (CSIS2022 + CSIS2021 Lab), written by Muhammad Mikran.

## What it does

Encrypts and decrypts text with a Caesar cipher, shifting each letter by a fixed number.

- `task1.py` encrypts and decrypts with shift 4. It has an encrypt function and a decrypt function that calls encrypt with a negative shift. The demo encrypts "MuhammadMikran".
- `task2.py` encrypts with shift 5. It handles lower case and upper case letters separately. The demo encrypts "mikran" and "MIKRAN".

## Concepts used

- Caesar cipher, shifting each letter by a fixed number
- Wrapping around the alphabet with modulo 26 (`% 26`)
- Upper case letters from A to Z, lower case letters from a to z
- Decryption as encryption with a negative shift
- The `if __name__ == "__main__":` guard

## Sample run

```
$ python3 task1.py
Caesar Cipher: MuhammadMikran Encrypted: QyleqqehQmover Decrypted: MuhammadMikran

$ python3 task2.py
Original 1: mikran
Original 2: MIKRAN
encrypted: rnpwfs
ENCRYPTED: RNPWFS
```

## How to run

```
cd 102-caesar-cipher
python3 task1.py
python3 task2.py
```

## What I learned

A Caesar cipher shifts each letter by a fixed number, wrapping around at the end of the alphabet. Upper case letters wrap from A to Z, lower case letters wrap from a to z. Decryption is encryption with the shift reversed.
