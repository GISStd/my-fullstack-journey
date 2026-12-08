from collections import Counter

text = "apple banana apple orange banana apple apple orange grape"
counter = Counter(text.split())

for word, n in counter.most_common():
    print(f"{word:<8} {'#' * n} ({n})")