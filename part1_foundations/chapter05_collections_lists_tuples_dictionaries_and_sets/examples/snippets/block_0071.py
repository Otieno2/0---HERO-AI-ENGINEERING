text = "the cat and the dog and the bird"
words = text.split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)

for word, count in sorted(counts.items()):
    print(f"{word:<6}{count:>3}")
