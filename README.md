# Information Security (CSIS2022 + CSIS2021 Lab)

This repository keeps my Python lab work for Information Security at UCP. The folders are numbered to match the learning records in my Computer Science Journey project.

## Labs

| No. | Lab | Main topics |
| --- | --- | --- |
| 101 | [Reverse a String and a File](101-reverse-string-and-file) | String slicing, reading and writing text files |
| 102 | [Caesar Cipher](102-caesar-cipher) | Letter shifts, modulo, encryption and decryption |
| 103 | [Brute Force on a Caesar Cipher](103-Brute-Force-on-ceasar-cipher) | Trying possible shifts to read Caesar-cipher text |

Each folder has a README with the files, run commands, and a short note about what I learned. The examples use Python 3 and do not need extra packages.

## Run the programs

Run commands from the repository folder:

```bash
cd 101-reverse-string-and-file
python3 reverse_str.py
python3 File_Read.py
```

```bash
cd 102-caesar-cipher
python3 task1.py
python3 task2.py
```

```bash
cd 103-Brute-Force-on-ceasar-cipher
python3 brute_force.py
python3 brute_force_again.py
```

`File_Read.py` reads `input.txt` from its current working directory and saves the reversed text as `output.txt`.
