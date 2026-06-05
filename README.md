# AI-Fake-News-Detection
AI-powered Fake News Detection System using NLP, TF-IDF Vectorization, Logistic Regression, Explainable AI, and URL-based News Analysis.


- Fake News Detection System

An AI-powered Fake News Detection System built using Natural Language Processing (NLP) and Machine Learning.

The application analyzes news articles, headlines, and URLs to classify whether the content is Real News or Fake News.

- Features
- Text Analysis

Analyze any news headline or article.
 
- URL Analysis

Paste a news article URL and automatically extract article content.

- Machine Learning

Uses:

TF-IDF Vectorization
Logistic Regression
Naive Bayes (comparison)
- Explainable AI

Displays the most influential words affecting the prediction.

- Prediction History

Stores recent predictions during the session.

- Modern Streamlit Interface

Professional dashboard with:

Metrics
Progress bars
Sidebar examples
Banner image
Dark theme
- Dataset

Dataset contains:

Category	Count
Fake News	23,478
Real News	21,211
Total	44,689
-Model Performance
Model	Accuracy
Naive Bayes	93.28%
Logistic Regression	98.72%
🛠️ Tech Stack
Programming
Python
NLP
NLTK
TF-IDF
Machine Learning
Scikit-learn
Logistic Regression
Naive Bayes
Deployment
Streamlit

Project Workflow
Data Collection
        ↓
Data Cleaning
        ↓
EDA
        ↓
Text Preprocessing
        ↓
TF-IDF Vectorization
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Streamlit Application
        ↓
Deployment
Text Preprocessing

The following NLP techniques were applied:

Lowercasing
Removing Punctuation
Tokenization
Stopword Removal
Stemming



Run Locally

Clone the repository:

git clone https://github.com/yourusername/Fake-News-Detection-System.git

Move into project directory:

cd Fake-News-Detection-System

Install dependencies:

pip install -r requirements.txt

Run Streamlit:

streamlit run app.py
- Future Improvements
Deep Learning Models (LSTM)
BERT-based Classification
Real-Time Fact Checking APIs
Multi-language News Detection
Explainable AI Dashboard

Author

Uday Deshmukh

Aspiring Data Analyst | Data Scientist | Machine Learning Enthusiast

LinkedIn: www.linkedin.com/in/deshmukh-ud 
