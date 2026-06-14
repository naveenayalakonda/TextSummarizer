import nltk
from nltk.tokenize import sent_tokenize
from collections import Counter
import string

# Download required packages
nltk.download('punkt')
nltk.download('punkt_tab')

# Input text
text = """
Artificial Intelligence is transforming industries around the world.
AI helps automate repetitive tasks and improves efficiency.
It is used in healthcare, education, finance, and transportation.
Machine learning is an important branch of AI.
AI will continue to shape the future with advanced technologies.
"""

# Split into sentences
sentences = sent_tokenize(text)

# Word frequency calculation
words = text.lower().split()

# Remove punctuation
words = [word.strip(string.punctuation) for word in words]

# Count word frequencies
word_freq = Counter(words)

# Sentence scoring
sentence_scores = {}

for sentence in sentences:
    for word in sentence.lower().split():
        if word in word_freq:
            sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

# Select top 2 important sentences
summary_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:2]

# Final summary
summary = " ".join(summary_sentences)

# Output
print("\nORIGINAL TEXT:\n")
print(text)

print("\nSUMMARY:\n")
print(summary)