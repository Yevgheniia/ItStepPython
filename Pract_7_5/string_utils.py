
def remove_punctuation(text):
    symbols = [",", ".", "?", "!", ";", ":"]

    for symbol in symbols:
        text = text.replace(symbol, "")

    return text

def count_vowels(text):
    symbols = ["а", "о", "у", "е", "и", "і", "є", "ї","ю","я",]
    count = 0
    for symbol in text:
        if symbol.lower() in symbols:
            count += 1
    print ("Голосних в тексті: ", count)
    return count

def is_palindrome(text):
