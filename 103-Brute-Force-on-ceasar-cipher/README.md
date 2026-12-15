# Program 103: Brute Force on a Caesar Cipher

These scripts try different Caesar-cipher shifts so I can compare the possible messages and look for readable text.

## Files

- `brute_force.py` tries keys 1 through 25 on `lipps asvph`.
- `brute_force_again.py` uses the same idea with two example messages.

The scripts shift alphabetic characters backward and leave spaces and punctuation unchanged. This is a basic practice example, not secure encryption.

## Run

Run these commands from this folder:

```bash
python3 brute_force.py
python3 brute_force_again.py
```

## What I learned

A short Caesar cipher has only 25 non-zero shifts to try. Printing each result makes it possible to spot the original message without knowing the key first.
