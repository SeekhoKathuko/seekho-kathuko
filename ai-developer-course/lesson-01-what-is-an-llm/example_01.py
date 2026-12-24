# AI Developer Lesson 1: What Is an LLM?
# Section: Example 1: A tiny next-word predictor
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

text = ("the train is late today . the train is on platform two . "
        "the bus is late today . the train is crowded today .")
words = text.split()

follows = {}
for current, nxt in zip(words, words[1:]):
    follows.setdefault(current, {})
    follows[current][nxt] = follows[current].get(nxt, 0) + 1

print("After 'is':", follows["is"])

word, sentence = "the", ["the"]
while word != ".":
    options = follows[word]
    word = max(options, key=options.get)    # most common next word
    sentence.append(word)
print(" ".join(sentence))
