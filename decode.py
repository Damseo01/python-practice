def rle_encode(text):
    result = ""
    i = 0

    while i < len(text):
        count = 1

        while i + 1 < len(text) and text[i] == text[i + 1]:
            count += 1
            i += 1

        result += text[i] + str(count)
        i += 1

    return result
def rle_decode(encoded):
    result = ""
    i = 0

    while i < len(encoded):
        letter = encoded[i]
        i += 1

        count = ""

        while i < len(encoded) and encoded[i].isdigit():
            count += encoded[i]
            i += 1

        result += letter * int(count)

    return result