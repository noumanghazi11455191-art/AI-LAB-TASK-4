# LUHN Algorithm

"""def luhn_check(card_number):
    total = 0
    reverse_digits = card_number[::-1]
    for i in range(len(reverse_digits)):
        digit = int(reverse_digits[i])
        if i % 2 == 1:
            digit = digit * 2
            if digit > 9:
                digit = digit - 9
        total = total + digit
    if total % 10 == 0:
        return True
    else:
        return False
num = input("Enter card number: ")

if luhn_check(num):
    print("Valid card number")
else:
    print("Invalid card number")"""


# Remove punctuations

"""string = input("Enter a sentence: ")

punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

result = ""

for char in string:
    if char not in punctuations:
        result = result + char

print("Sentence without punctuation:")
print(result)"""

# Sort words alphabetically

sentence = input("Enter a sentence: ")
words = sentence.split()
words.sort()
print("Sorted sentence:")
for word in words:
    print(word)