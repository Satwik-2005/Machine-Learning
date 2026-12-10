import streamlit as st
import pandas as pd
import numpy as np



st.title("StreamLit Text Input")



# text Input Widget
name = st.text_input("Enter you Name : ")
if name:
    st.write(f'Hello, {name}! Welcome to StreamLit.')



# slider widget
age = st.slider("Enter your Age : ", 1, 100, 25)
st.write(f'You are {age} years old.')



# select box widget
options = ['Python', 'Java', 'C++', 'JavaScript']
language = st.selectbox("Select your favorite programming language: ", options)
st.write(f'Your favorite programming language is {language}.')



# dataframe display
data = {
    'name' : ['Alice', 'Bob', 'Charlie', 'David'],
    'age' : [24, 30, 22, 35],
    'city' : ['New York', 'Los Angeles', 'Chicago', 'Houston']
}



df = pd.DataFrame(data)
df.to_csv('sample_data.csv')
st.write("Here is the DataFrame:" , df)



# file uploader widget
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file is not None:
    file_df = pd.read_csv(uploaded_file)
    st.write("Here is the content of the uploaded file:")
    st.write(file_df)



# Go to Streamlit.io to check all the widgets inside StreamLit