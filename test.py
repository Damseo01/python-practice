def count_words(words):
    frequency = {}

    for word in words:
        word = word.lower()
        word = word.replace(",", "")
        word = word.replace(".", "")

        if word != "":
            if word in frequency:
                frequency[word] += 1
            else:
                frequency[word] = 1

    return frequency


def most_frequent(freq):
    if not freq:
        return ""

    highest_word = ""
    highest_count = 0

    for word in freq:
        if freq[word] > highest_count:
            highest_count = freq[word]
            highest_word = word

    return highest_word


text = "Python is fun, and Python is powerful!"
words = text.split()

frequency = count_words(words)
word = most_frequent(frequency)

print(frequency)
print("Most frequent word:", word, frequency[word])