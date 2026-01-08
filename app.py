import streamlit as st
import pickle

st.image(r'https://user-images.githubusercontent.com/37560890/159529916-3e94cbe8-bfd7-4d2e-83ef-6dec48b99c10.png')

st.title('Email Spam and Ham Classification')

with open(r'model.pkl','rb') as file:
    Model = pickle.load(file)

text = st.text_input("Enter the Email")

if st.button('Predict'):
    result = Model.predict([text])[0]
    if result == 'spam':
        st.image(r"https://blogs.mtu.edu/it/files/2024/05/spam.png")
    else:
        st.image(r"https://img.freepik.com/premium-vector/inbox-email-icon-white_116137-5901.jpg")