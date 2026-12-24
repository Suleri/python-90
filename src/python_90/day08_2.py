text = """The team shipped the model on Friday. The model passed every test, but the team
found a bug in the data. The data came from an old system, and the old system dropped
every tenth row of data. The team fixed the bug, reran every test, and shipped the model on Monday."""

word_counts = {}
for word in text.lower().split():
    word = word.strip(".,;:!?\"'()[]{}“”‘’")
    if word:
        word_counts[word] = word_counts.get(word, 0) + 1

for word in sorted(word_counts, key=word_counts.get, reverse=True):
    print(f"{word}: {word_counts[word]}")