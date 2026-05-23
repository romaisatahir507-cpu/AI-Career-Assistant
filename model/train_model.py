# Train ML Model

# Import librariesimport sys
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(BASE_DIR)

sys.path.append(PARENT_DIR)

import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from utils.preprocess import preprocess_text

# Load dataset
data = pd.read_csv("data/careers.csv")

# Apply preprocessing on skills column
data["clean_skills"] = data["required_skills"].apply(preprocess_text)

# Convert text into numbers using TF-IDF 
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(data["clean_skills"])

# Target labels (career names)
y = data["career"]

# Train model
model = LogisticRegression()
model.fit(X,y)

# Save model
with open("career_model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save vectorizer
with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model and Vectorizer saved successfully !")