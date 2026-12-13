alphabet = []
for i in range(26):
    alphabet.append(chr(97 + i))

word = input("Enter encrypted word: ")
shift = int(input("Enter shift value: "))

word = word.lower()
decrypted = ""

for char in word:
    if char in alphabet:
        index = alphabet.index(char)
        new_index = index - shift

        while new_index < 0:
            new_index = new_index + 26

        decrypted = decrypted + alphabet[new_index]
    else:
        decrypted = decrypted + char

print("Decrypted word:", decrypted)