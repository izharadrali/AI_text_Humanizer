**🚀 AI Text Humanizer**

Convert AI-generated text into natural, human-like writing — instantly.

This Streamlit-based application rewrites AI-generated or robotic-sounding text into more natural, human-readable language. It uses NLP techniques such as POS tagging, synonym replacement, and similarity scoring to produce unique, human-like variations of any given text.

Perfect for students, writers, freelancers, and anyone who wants to make text sound more natural and reduce AI detection scores.

**✨ Features
✅ Humanizes AI-generated text**

Converts robotic or generic AI text into something more natural, expressive, and human-like.

**🧠 NLP-powered rewriting**

**Uses:**

TextBlob for POS tagging

WordNet for synonym replacement

NLTK for tokenization and processing

**📊 Similarity Score**

After rewriting, the app shows how similar the new text is to the original (in %).

**🎨 Custom UI & Styling**

Includes a visually appealing layout with:

Custom CSS

Sidebar with app details

Highlight boxes

Footer branding

**⚡ Built with Streamlit**

Runs directly in your browser — no complex setup required.


**1. Install dependencies**
pip install -r requirements.txt

**2. Download NLTK corpora (optional)**

The app already downloads them automatically, but you may run:

import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')

**▶️ How to Run**
streamlit run v5_NLP_project.py


Your browser will automatically open the app at:

http://localhost:8501

**🧩 How It Works**

You paste AI-generated text into the input box.

The app runs NLP analysis to determine:

Adjectives

Adverbs

Sentence structure

The app replaces selected words with human-like synonyms using WordNet.

The system generates:

Humanized text

Similarity percentage compared to original

📁 Project Structure
├── app.py               # Streamlit application
├── requirements.txt      # Dependencies
└── README.md             # Documentation

**📸 UI Preview**

(Add your app screenshot here if available)

**🏷️ Technologies Used**

Python

Streamlit

NLTK

WordNet

TextBlob

SequenceMatcher (difflib)

HTML & CSS

**👨‍💻 Developer**

Developed by: **Muhammad Izhar Adrali**
Feel free to connect or contribute!
