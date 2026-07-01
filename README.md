# SMS Spam Classification Website

## Overview
A simple web app to classify SMS messages as **Spam** or **Ham** using a pre-trained scikit-learn model and TF-IDF vectorizer.

**Features:**
- 🔮 **Real-time SMS prediction** w/ confidence (MultinomialNB, 97% precision)
- 📊 **Full EDA dashboard** (imbalance pie, stats, top words) - referenced from notebook
- 📱 **Responsive tabs** (Predict | EDA)
- ⚡ **AJAX + Chart.js** visuals
- 🔧 **Fixed preprocessing** matching notebook transform_text

## Quick Start
1. **Activate venv & install deps:** 
   ```
   venv\\Scripts\\activate
   pip install -r requirements.txt
   ```
2. **Run the app:**
   ```
   python app.py
   ```
3. **Open browser:** http://localhost:5000

## Test Examples
- **Spam:** "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121 to receive entry question(std txt rate)T&C's apply 08452810075over18's"
- **Ham:** "Ok lar... Joking wif u oni..."

## Files
- `app.py` - Flask backend (loads model.pkl, vectorizer.pkl)
- `templates/index.html` - Frontend form
- `static/css/style.css` - Styling
- `static/js/script.js` - AJAX logic
- `model.pkl`, `vectorizer.pkl` - Trained model

## Troubleshooting
- Model load error? Check joblib/scikit-learn versions.
- Port busy? Kill processes or change port in app.py.

Built with Flask + scikit-learn.
