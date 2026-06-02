def caesar_cipher(text, shift):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    text = text.lower()

    for char in text:
        if char in alphabet:
            index = alphabet.index(char)
            new_index = (index + shift) % 26
            result += alphabet[new_index]
        else:
            result += char  # keeps spaces, numbers, etc.

    return result


# Input from user
message = input("Enter message: ")
key = int(input("Enter shift value: "))

encrypted = caesar_cipher(message, key)
decrypted = caesar_cipher(encrypted, -key)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)