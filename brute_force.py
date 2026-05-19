from caesar import decrypt


def brute_force(ciphertext):
    print(f"Trying all 25 possible shifts on: {ciphertext}\n")
    for shift in range(1, 26):
        guess = decrypt(ciphertext, shift)
        print(f"Shift {shift:2d}: {guess}")


if __name__ == "__main__":
    ciphertext = input("Paste encrypted message: ")
    brute_force(ciphertext)
