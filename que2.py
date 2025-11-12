def wordBreak(s, wordDict):
    word_lengths = []
    for word in wordDict:
        word_lengths.append(len(word))

    can_form = []
    for i in range(len(s) + 1):
        can_form.append(False)
    can_form[0] = True

    for i in range(1, len(s) + 1):
        for j in range(len(wordDict)):
            word_length = word_lengths[j]
            if i >= word_length and can_form[i - word_length]:
                if s[i - word_length:i] == wordDict[j]:
                    can_form[i] = True
                    break

    return can_form[len(s)]

print("Please enter the string to check:")
input_string = input().strip()

print("Enter dictionary words separated by commas:")
words_input = input()
dictionary_words = []
for word in words_input.split(","):
    cleaned_word = word.strip()
    if cleaned_word != "":
        dictionary_words.append(cleaned_word)

can_be_segmented = wordBreak(input_string, dictionary_words)

if can_be_segmented:
    print("Yes, the string can be segmented.")
else:
    print("No, the string cannot be segmented.")
