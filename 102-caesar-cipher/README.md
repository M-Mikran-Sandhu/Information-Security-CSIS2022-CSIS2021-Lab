# 102 — Caesar Cipher

Week 2, Information Security Lab. From the email "WEEK 2 Caesar Cipher", 8 December 2026, from MMH. Files uploaded unchanged.

## What it does

`task1.py` encrypts and decrypts with a Caesar cipher, shift 4. It has an encrypt function and a decrypt function that calls encrypt with a negative shift. The demo encrypts "MuhammadMikran".

`task2.py` encrypts with a Caesar cipher, shift 5. It handles lower case and upper case separately. The demo encrypts "mikran" and "MIKRAN".

## How to run

```
python3 task1.py
python3 task2.py
```

## Sample run

```
Caesar Cipher: MuhammadMikran Encrypted: QyleqqehQmover Decrypted: MuhammadMikran
Original 1: mikran
Original 2: MIKRAN
encrypted: rnpwfs
ENCRYPTED: RNPWFS
```

## What I learned

A Caesar cipher shifts each letter by a fixed number, wrapping around at the end of the alphabet. Upper case letters wrap from A to Z, lower case letters wrap from a to z. Decryption is encryption with the shift reversed.
