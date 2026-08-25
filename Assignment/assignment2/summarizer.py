import sys
sys.path.insert(0, r'C:\Users\abcom\AppData\Roaming\Python\Python312\site-packages')

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import heapq

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

def summarize(file_name, text_type):
    print("=" * 60)
    print(f"SUMMARIZING: {text_type}")
    print("=" * 60)

    text = open(file_name, "r").read()
    print("\nORIGINAL TEXT:")
    print(text)

    sentences = sent_tokenize(text)
    words = word_tokenize(text.lower())

    stop_words = set(stopwords.words("english"))
    filtered_words = [w for w in words if w.isalnum() and w not in stop_words]

    word_freq = {}
    for word in filtered_words:
        word_freq[word] = word_freq.get(word, 0) + 1

    sentence_scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in word_freq:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + word_freq[word]

    summary_sentences = heapq.nlargest(3, sentence_scores, key=sentence_scores.get)
    summary = " ".join(summary_sentences)

    print("\nSUMMARY:")
    print(summary)
    print(f"\nOriginal Sentences: {len(sentences)}")
    print(f"Summary Sentences: 3")
    print(f"Compression Rate: {round((1 - 3/len(sentences)) * 100)}%")
    print("=" * 60)
    print()

summarize("C:/Users/abcom/Downloads/Assignment/Assignment2/news_article.txt", "News Article")
summarize("C:/Users/abcom/Downloads/Assignment/Assignment2/science_text.txt", "science text")
summarize("C:/Users/abcom/Downloads/Assignment/Assignment2/story_text.txt", "story text")


print("✅ ALL 1 DOCUMENTS SUMMARIZED SUCCESSFULLY!")