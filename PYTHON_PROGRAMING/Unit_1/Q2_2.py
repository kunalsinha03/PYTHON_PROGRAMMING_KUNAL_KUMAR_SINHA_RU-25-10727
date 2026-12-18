# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 1
# Question: 1.2

import re

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = text.split()

print("\n--- TEXT REPORT ---")
print("Word Count:", len(words))

sentences = re.findall(r'[.!?]+', text)
print("Sentence Count:", len(sentences))

upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindrome = []
reversed_words = []

for word in words:
    clean = word.lower().strip(".,!?;:")
    if len(clean) > 0 and clean == clean[::-1]:
        palindrome.append(word)

    reversed_words.append(word[::-1])

print("Palindrome Words:", palindrome)
print("Reversed Words:", reversed_words)

# Mask email and phone numbers
masked = re.sub(r'\b[\w.-]+@[\w.-]+\.\w+\b', '***@***.com', text)
masked = re.sub(r'\b\d{10}\b', '******' + '****', masked)

print("Masked Preview:", masked)

# Password Validation
print("\n--- PASSWORD SECURITY REPORT ---")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]

names = [
    "Minimum 10 characters",
    "Uppercase and lowercase",
    "At least one digit",
    "At least one special symbol",
    "No spaces"
]

score = 0

for i in range(5):
    if rules[i]:
        print(names[i], ": Passed")
        score += 1
    else:
        print(names[i], ": Failed")

print("Password Strength:", score, "/ 5")