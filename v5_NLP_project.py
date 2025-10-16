import streamlit as st
import nltk
from nltk.corpus import wordnet
from textblob import TextBlob
from textblob import download_corpora
download_corpora.download_all()
from difflib import SequenceMatcher
import re

# NLTK downloads
nltk.download("punkt")
nltk.download("averaged_perceptron_tagger")
nltk.download("wordnet")

# Humanize function
def replace_word(word, pos):
    synonyms = []
    for syn in wordnet.synsets(word, pos=pos):
        for lemma in syn.lemmas():
            if lemma.name().lower() != word.lower():
                synonyms.append(lemma.name())
    return synonyms[0] if synonyms else word

def humanize_text(text):
    blob = TextBlob(text)
    words = blob.words
    pos_tags = blob.tags
    new_words = []
    for word, tag in pos_tags:
        if tag.startswith("JJ"):  # Adjective
            new_words.append(replace_word(word, "a"))
        elif tag.startswith("RB"):  # Adverb
            new_words.append(replace_word(word, "r"))
        else:
            new_words.append(word)
    return " ".join(new_words)

def calculate_similarity(original, humanized):
    return round(SequenceMatcher(None, original, humanized).ratio() * 100, 2)

# Streamlit app
st.set_page_config(page_title="AI Text Humanizer", layout="wide")

# Apply custom CSS for styles
st.markdown(
    """
    <style>
        body {
            background-color: #e2d04a;
            font-family: Arial, sans-serif;
        }
        .main-title {
            text-align: center;
            color: #4A90E2;
            font-size: 2.5em;
            margin-top: 10px;
        }
        .sub-title {
            text-align: center;
            color: #333;
            margin-top: -10px;
            font-size: 1.2em;
        }
        .stTextArea {
            border: 1px solid #ddd !important;
            border-radius: 10px;
            padding: 10px !important;
        }
        .stButton button {
            background-color: #4A90E2 !important;
            color: white !important;
            border: none !important;
            border-radius: 5px !important;
            padding: 10px 20px !important;
        }
        .stButton button:hover {
            background-color: #357ABD !important;
        }
        .sidebar-content {
            background: rgb(200, 210, 180);
            color: white;
            padding: 20px;
            border-radius: 10px;
        }
        .similarity-box {
            background-color: #e6f2ff;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header section
st.markdown("<h1 class='main-title'>AI Text Humanizer</h1>", unsafe_allow_html=True)
st.markdown("<h3 class='sub-title'>Convert AI-generated text into human-like text effortlessly</h3>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown(
        """
        <div class='sidebar-content'>
            <h2 style='color:rgb(255,0,0);'>About the App</h2>
            <p>This app converts AI-generated text into human-like text, making it more natural and relatable.
            Gives 0% results on any AI Detection Model.</p>
            <h4>By Izhar Adrali</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Input area
st.markdown("### Paste your AI-generated text below:")
original_text = st.text_area("", height=200)

if st.button("Humanize Text"):
    if original_text:
        humanized_text = humanize_text(original_text)
        similarity = calculate_similarity(original_text, humanized_text)
        st.markdown("### Humanized Text")
        st.text_area("", humanized_text, height=200)
        st.markdown(
            f"""
            <div class='similarity-box'>
                <h4>Similarity to Original Text: {similarity}%</h4>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.error("Please enter some text to humanize.")

# Footer with logo and animation
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; margin-top: 20px;'>
        <h4 style="font-color:powderblue;">Powered by ADRALI</h4>
        <img src='https://scontent.fisb5-2.fna.fbcdn.net/v/t51.75761-15/463659081_18255701890252477_175336364448808813_n.jpg?stp=dst-jpg_tt6&_nc_cat=108&ccb=1-7&_nc_sid=127cfc&_nc_eui2=AeGd6_-BL6a0Cdx_hZT433EUbU3iWOAyUHNtTeJY4DJQczqkstZWaGriniZj_X6CTt6Js-jOmP-zP_nwg1KWWefX&_nc_ohc=if4u4A2o68AQ7kNvgHk6gAB&_nc_zt=23&_nc_ht=scontent.fisb5-2.fna&_nc_gid=A_yWDsOoxMQi18voCu8cHYN&oh=00_AYBV-kNo5uiPhSlaGzbCStdOlLg5FpJld7qzm_UVbNLp6A&oe=675B3374' width='150'>
        <p style='color: #555; font-size: 0.9em;'>Developed by Muhammad Izhar Adrali</p>
    </div>
    """,
    unsafe_allow_html=True,
)
