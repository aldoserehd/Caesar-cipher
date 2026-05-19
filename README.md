# Caesar Cipher

A simple Caesar cipher encryptor and decryptor in Python, plus a brute force script that shows why this cipher is weak.

## What is a Caesar cipher?
You shift each letter in your message by a fixed number of positions in the alphabet. Example with shift=3:
```
HELLO -> KHOOR
```
Julius Caesar used this to send military messages.

## Usage

Encrypt or decrypt:
```
python caesar.py
```

Crack a message without knowing the shift:
```
python brute_force.py
```

## Why is it weak?
There are only 25 possible shifts, so an attacker can just try all of them. `brute_force.py` does exactly that.
