import pickle
import os

# Get absolute path to this file's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model
try:
    with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    raise FileNotFoundError("model.pkl not found. Please train the model first using train_model.py")
except Exception as e:
    raise RuntimeError(f"Error loading model: {str(e)}")

# Load vectorizer
try:
    with open(os.path.join(BASE_DIR, "vectorizer.pkl"), "rb") as f:
        vectorizer = pickle.load(f)
except FileNotFoundError:
    raise FileNotFoundError("vectorizer.pkl not found. Please train the model first using train_model.py")
except Exception as e:
    raise RuntimeError(f"Error loading vectorizer: {str(e)}")

def predict_news(text):
    """
    Predict whether a news article is FAKE or REAL.

    Args:
        text (str): News article content

    Returns:
        dict: prediction result and confidence score
    """

    if not text or len(text.strip()) == 0:
        return {
            "prediction": "Invalid input",
            "confidence": 0.0
        }

    try:
        # Vectorize input text
        text_tfidf = vectorizer.transform([text])

        # Predict class
        prediction = model.predict(text_tfidf)[0]

        # Predict probability
        probability = float(model.predict_proba(text_tfidf).max())

        label = "FAKE" if prediction == 0 else "REAL"

        return {
            "prediction": label,
            "confidence": round(probability * 100, 2)
        }
    except Exception as e:
        return {
            "prediction": "Error during prediction",
            "confidence": 0.0,
            "error": str(e)
        }
