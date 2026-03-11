import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Get absolute path to this file's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Load datasets
fake_df = pd.read_csv(os.path.join(BASE_DIR, "dataset/Fake.csv"))
true_df = pd.read_csv(os.path.join(BASE_DIR, "dataset/True.csv"))

# 2. Add labels
fake_df["label"] = 0   # Fake
true_df["label"] = 1   # Real

# 3. Combine datasets
df = pd.concat([fake_df, true_df], axis=0)
df = df.sample(frac=1).reset_index(drop=True)  # shuffle

# 4. Select required columns
df = df[["text", "label"]]
df.dropna(inplace=True)

# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["label"],
    test_size=0.2,
    random_state=42
)

# 6. TF-IDF Vectorization
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_df=0.7
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 7. Train Model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

# 8. Evaluation
y_pred = model.predict(X_test_tfidf)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 9. Save Model & Vectorizer
with open(os.path.join(BASE_DIR, "models/model.pkl"), "wb") as f:
    pickle.dump(model, f)

with open(os.path.join(BASE_DIR, "models/vectorizer.pkl"), "wb") as f:
    pickle.dump(vectorizer, f)

print("\nModel and Vectorizer saved successfully!")
