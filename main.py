from wordcount import count_words, count_lines, count_chars, count_sentences

text = "Hello world. How are you?"

print("words=", count_words(text))
print("lines=", count_lines(text))
print("chars=", count_chars(text))
print("sentences=", count_sentences(text))
