# Text Cleaning


# import required libraries
import nltk
from nltk.corpus import stopwords
import string

# Download stopwords (only the first time)
nltk.download('stopwords')

# Function to clean text
def preprocess_text(text):
    """
    This function :
    - Converts text to lowercase
    - Removes punctuation
    - Removes stopwords (like 'and',  'is')
    """

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # Remove stopwords
    words = text.split()
    filtered_words = [word for word in words if word not in stopwords.words('english')]

    # Join words back
    return " ".join(filtered_words)