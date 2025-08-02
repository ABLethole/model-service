import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from npl_model_data import X_TRAIN,Y_TRAIN

MODEL_PATH = "model/saved_model.joblib"
VECTORIZER_PATH = "model/saved_vectorizer.joblib"



def train_model():
    """Train a model and vectorizer, then save them."""
    vectorizer = TfidfVectorizer()
    X_vec = vectorizer.fit_transform(X_TRAIN)

    model = LogisticRegression()
    model.fit(X_vec, Y_TRAIN)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

    print("Trained and saved model/vectorizer.")
    return model, vectorizer

def load_model():
    """Load model and vectorizer from disk."""
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    print("Loaded model/vectorizer from disk.")
    return model, vectorizer

def get_model():
    """Try to load model; train if not found."""
    if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
        return load_model()
    else:
        print("Model files not found. Training new model...")
        return train_model()
