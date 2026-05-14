import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
import streamlit as st

def load_model():
    df = pd.read_csv("youtube_comments.csv")
    model = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('clf', LogisticRegression())
    ])
    model.fit(df['comment'], df['label'])
    return model

model = load_model()

st.title("Youtube Comment Classifier")
st.write("Classify your comment as Toxic or Supportive")
user_imput = st.text_area("Enter a youtube comment")

if user_imput:
    prediction = model.predict([user_imput])[0]
    if prediction == "toxic":
        st.error("This comment is likely **Toxic**")
    else:
        st.success("This comment is supportive") 