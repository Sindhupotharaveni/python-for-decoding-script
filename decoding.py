import string

# Morse code and corresponding characters
morse_code = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
    "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
    "..-", "...-", ".--", "-..-", "-.--", "--..",
    "-----", ".----", "..---", "...--", "....-", ".....",
    "-....", "--...", "---..", "----.", "/", ""
]

english_alphabet = list(string.ascii_uppercase) + \
                   [str(i) for i in range(10)] + [" ", ""]

# Input message
message = input("Enter a message to be translated: ")

# 🔹 English to Morse
print("Morse code:", end=" ")
for ch in message:
    if ch.isalpha():
        print(morse_code[ord(ch.upper()) - ord('A')], end=" ")
    elif ch.isdigit():
        print(morse_code[int(ch) + 26], end=" ")
    elif ch.isspace():
        print("/", end=" ")
    else:
        print(" ", end=" ")

print()

# 🔹 Morse to English
print("English:", end=" ")
tokens = message.split(" ")

for token in tokens:
    if token == "":
        continue
    for i in range(len(morse_code)):
        if token == morse_code[i]:
            print(english_alphabet[i], end="")
            break

print()