from Pract_7_5.string_utils import remove_punctuation, count_vowels, is_palindrome

text = "xssdc!cwdec,wds:"
text = remove_punctuation(text)
print(text)

text = "АрараоЄЮа"
count_vowels(text)

result = is_palindrome("level")
if result == "False":
    print("Не паліндром")
else:
    print("Паліндром")