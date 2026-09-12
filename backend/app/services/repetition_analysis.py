import re
import nltk
from collections import Counter
from typing import List, Dict

# Download stopwords if not already downloaded
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

from nltk.corpus import stopwords

# Get common English stop words (the, is, and, a, etc.)
STOP_WORDS = set(stopwords.words('english'))

# Add extra common words that aren't meaningful in this context
STOP_WORDS.update([
    'would', 'could', 'should', 'also', 'really', 'very', 'just',
    'much', 'many', 'going', 'get', 'got', 'one', 'two', 'three',
    'first', 'second', 'thing', 'things', 'way', 'said', 'think',
    'know', 'want', 'need', 'make', 'good', 'great', "im", "ive",
    "dont", "cant", "wont", "isnt", "arent", "wasnt"
])


def analyze_repeated_words(transcript: str, top_n: int = 10) -> List[Dict]:
    """
    Find the most frequently repeated meaningful words in the transcript.

    Args:
        transcript: The full transcript text
        top_n: How many top words to return

    Returns:
        List of dicts with word and count, e.g. [{"word": "presentation", "count": 7}]
    """
    # Clean text: lowercase and remove punctuation
    text = transcript.lower()
    text = re.sub(r'[^\w\s]', '', text)

    # Split into words
    words = text.split()

    # Filter: remove stop words and very short words (1-2 chars)
    meaningful_words = [
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    ]

    # Count occurrences
    word_counts = Counter(meaningful_words)

    # Return top N words that appear more than once
    top_words = [
        {"word": word, "count": count}
        for word, count in word_counts.most_common(top_n)
        if count > 1
    ]

    return top_words
