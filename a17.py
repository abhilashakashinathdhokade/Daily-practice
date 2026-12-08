# Word Counter in Sentence
sentence = input("Type a sentence: ").strip()
words = sentence.split()

print("Total words:", len(words))
print("Total characters (no spaces):", len(sentence.replace(" ", "")))