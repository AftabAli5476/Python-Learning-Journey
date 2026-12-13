# Task 3: Simple encryption
message = input("Enter message (lowercase only): ")
shift = 3
encrypted = ""

for char in message:
    if char in alphabet:
        index = alphabet.index(char)
        new_index = (index + shift) % 26
        encrypted += alphabet[new_index]
    else:
        encrypted += char  # keep spaces or symbols

print("Encrypted message:", encrypted)
