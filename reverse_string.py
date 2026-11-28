def reverse_string(text):

    if len(text) == 0:
        return text

    return reverse_string(text[1:]) + text[0]
word = "PYTHON"

print("Original String:", word)
print("Reversed String:", reverse_string(word))
