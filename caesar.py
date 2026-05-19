def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("=== Caesar Cipher ===")
    print("1. Encrypt")
    print("2. Decrypt")
    choice = input("Pick 1 or 2: ").strip()

    message = input("Enter your message: ")
    shift = int(input("Enter shift number (1-25): "))

    if choice == "1":
        print("Encrypted:", encrypt(message, shift))
    elif choice == "2":
        print("Decrypted:", decrypt(message, shift))
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
