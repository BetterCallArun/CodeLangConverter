import streamlit as st
from converter_utils import convert
import base64

st.set_page_config(
    page_title="CodeConverter.AI",
    page_icon="🔄",
    layout="centered"
)

# streamit page title
st.title("🔄 CodeConverter App - Gemini")

col1, col2 = st.columns(2)

with col1:
    input_languages_list = ["Javascript","Python","Go","Java","Kotlin","PHP","C#","R","Ruby","C","C++"]
    input_language = st.selectbox(label="Input Language", options=input_languages_list)

with col2:
    output_languages_list = [x for x in input_languages_list if x != input_language]
    output_language = st.selectbox(label="Output Language", options=output_languages_list)

input_text = st.text_area("Type the code to be converted")

if st.button("Convert"):
    converted_code = convert(input_language, output_language, input_text)
    st.success(converted_code)

    def get_text_download_link(text, filename, text_link):
        """Generates a link allowing the text to be downloaded"""
        b64 = base64.b64encode(text.encode()).decode()  # some strings
        href = f'<a href="data:text/plain;base64,{b64}" download="{filename}">{text_link}</a>'
        return href
    
    text_link = 'Download Response'
    # this is the filename for the download 
    filename = 'output.{}'

    st.markdown(get_text_download_link(converted_code, filename, text_link), unsafe_allow_html=True)