import streamlit as st
from converter_utils import convert
import base64

st.set_page_config(
    page_title="CodeConverter.AI",
    page_icon="🔄",
    layout="centered"
)

st.title("🔄 CodeConverter App - Gemini")

col1, col2 = st.columns(2)

with col1:
    input_languages_list = ["Javascript","Python","Go","Java","Kotlin","PHP","C#","R","Ruby","C","C++"]
    input_language = st.selectbox(label="Input Language", options=input_languages_list)

with col2:
    output_languages_list = [x for x in input_languages_list if x != input_language]
    output_language = st.selectbox(label="Output Language", options=output_languages_list)

extensions = {
    "JavaScript": "js",
    "Python": "py",
    "Go": "go",
    "Java": "java",
    "Kotlin": "kt",
    "PHP": "php",
    "C#": "cs",
    "R": "r",
    "Ruby": "rb",
    "C": "c",
    "C++": "cpp"
}

input_text = st.text_area("Type the code to be converted")

uploaded_file = st.file_uploader("Choose a file", type=['txt', 'py', 'js', 'java','c', 'cpp', 'rb', 'go', 'kt', 'php', 'cs', 'r'])
if uploaded_file is not None:
    file_details = {"FileName":uploaded_file.name,"FileType":uploaded_file.type,"FileSize":uploaded_file.size}
    st.write(file_details)
    data = uploaded_file.getvalue()
    input_text = data.decode("utf-8")
    print("Input code:",input_text)
    st.text_area("Type the code to be converted", value=input_text)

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
    filename = 'output.{}'.format(extensions[output_language])
    st.markdown(get_text_download_link(converted_code, filename, text_link), unsafe_allow_html=True)