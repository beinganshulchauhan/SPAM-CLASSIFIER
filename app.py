from flask import Flask, render_template, request, jsonify
import joblib
import pickle
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from nltk.tokenize import word_tokenize, sent_tokenize
import string
import os

app = Flask(__name__)

# Load NLTK data and model/vectorizer
print('Initializing NLTK...')
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    print('Downloading NLTK data...')
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('stopwords', quiet=True)

print('Loading model and vectorizer...')
try:
    model = joblib.load('model.pkl')
    vectorizer = joblib.load('vectorizer.pkl')
    print(f'Model loaded: {type(model).__name__}')
    print(f'Vectorizer loaded: {type(vectorizer).__name__}')
    print('Model and vectorizer loaded successfully!')
except Exception as e:
    print(f'Error loading model.pkl: {e}')
    print(f'Working dir: {os.getcwd()}')
    print(f'model.pkl exists: {os.path.exists("model.pkl")}')
    print(f'vectorizer.pkl exists: {os.path.exists("vectorizer.pkl")}')
    model = None
    vectorizer = None

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or vectorizer is None:
        return jsonify({'error': 'Model not loaded'}), 500

    sms = request.json.get('sms', '')
    if not sms:
        return jsonify({'error': 'No SMS provided'}), 400

# Preprocess like notebook then transform
    processed_sms = transform_text(sms)
    sms_vec = vectorizer.transform([processed_sms])
    prediction = model.predict(sms_vec)[0]
    probability = model.predict_proba(sms_vec)[0]

    result = 'Spam' if prediction == 1 else 'Ham'
    spam_prob = probability[1] if prediction == 1 else probability[0]

    return jsonify({
        'result': result,
        'confidence': f'{spam_prob:.2%}',
        'sms': sms,
        'processed': processed_sms  # For debugging
    })

def transform_text(text):
    """Exact preprocessing from notebook"""
    text = text.lower()
    text = word_tokenize(text)
    
    # Alphanumeric only
    y = [i for i in text if i.isalnum()]
    text = y[:]
    y.clear()
    
    # Remove stopwords/punctuation
    for i in text:
        if i not in stop_words and i not in string.punctuation:
            y.append(i)
    text = y[:]
    y.clear()
    
    # Stemming
    for i in text:
        y.append(ps.stem(i))
    
    return " ".join(y)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

