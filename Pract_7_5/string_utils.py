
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
    for i in range(len(text) // 2):
        if text[i] != text[len(text) - 1 - i]:
            return False
    return True

if __name__ == "__main__":
    print(is_palindrome("level"))

if __name__ == "__main__":
    print(count_vowels("Арвє"))

