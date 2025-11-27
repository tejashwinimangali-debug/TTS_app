import streamlit as st
from gtts import gTTS
import PyPDF2
import tempfile

# Function to extract text from PDF
def extract_text_from_pdf(pdf_file):
    try:
        reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return ""

# Streamlit page setup
st.set_page_config(page_title="Text-to-Speech App", page_icon="🔊", layout="centered")

# Background CSS
page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
background-image: url('https://images.unsplash.com/photo-1517694712202-14dd9538aa97');
background-size: cover;
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

# Title and description
st.markdown("<h1 style='text-align:center;'>🔊✨ Text to Speech Converter ✨🔊</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Upload text or PDF and listen in Telugu or Hindi 🎧📚</p>", unsafe_allow_html=True)

# Input selection
input_type = st.radio("Choose Input Type 📥", ["Text", "PDF"])

text = ""
if input_type == "Text":
    text = st.text_area("Enter your text here ✍️:")
else:
    pdf_file = st.file_uploader("Upload PDF 📄", type=["pdf"])
    if pdf_file:
        text = extract_text_from_pdf(pdf_file)
        if text:
            st.success("PDF text extracted successfully! ✔️")
            st.text_area("Extracted Text:", text, height=200)
        else:
            st.warning("No text could be extracted from the PDF. 😕")

# Language selection
language = st.selectbox("Select Language 🌐", ["te", "hi"], format_func=lambda x: "Telugu 🇮🇳" if x=="te" else "Hindi 🇮🇳")

# Convert button
if st.button("Convert to Speech 🔉"):
    if text.strip():
        try:
            tts = gTTS(text=text, lang=language)
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
            tts.save(temp_file.name)
            st.audio(temp_file.name)
            st.success("Audio generated successfully! 🎉")
        except Exception as e:
            st.error(f"Error generating audio: {e}")
    else:
        st.error("Please enter or upload text first. ❌")

# Footer
st.markdown("<p style='text-align:center; opacity:0.8;'>Made with ❤️ and 🌟 using Streamlit</p>", unsafe_allow_html=True)