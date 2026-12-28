
import streamlit as st
from deep_translator import MyMemoryTranslator

# Page configuration
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍"
)


# Space Theme Background
st.markdown("""
<style>

/* Main space background */
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #44318a 0%, transparent 25%),
        radial-gradient(circle at 85% 15%, #123b70 0%, transparent 25%),
        radial-gradient(circle at 50% 85%, #24104b 0%, transparent 35%),
        radial-gradient(2px 2px at 20% 30%, white, transparent),
        radial-gradient(2px 2px at 70% 60%, white, transparent),
        radial-gradient(2px 2px at 40% 80%, white, transparent),
        radial-gradient(2px 2px at 90% 40%, white, transparent),
        #080d25;
    background-size: cover;
    background-attachment: fixed;
}

/* Text color */
.stApp, .stApp label, .stMarkdown {
    color: white;
}

/* Main heading */
h1 {
    color: #a8c7ff !important;
    text-shadow: 0 0 15px #536dfe;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #6545d5, #168aad);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 25px;
}

/* Input boxes */
.stTextArea textarea {
    background-color: #17213d;
    color: white;
    border: 1px solid #667eea;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] {
    background-color: #17213d;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Title
st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another easily!")

# Available languages
languages = {
    "English": "english",
    "Hindi": "hindi",
    "Marathi": "marathi",
    "French": "french",
    "Spanish": "spanish",
    "German": "german",
    "Japanese": "japanese",
    "Italian": "italian",
    "Portuguese": "portuguese",
    "Russian": "russian"
}

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Select Source Language",
        list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Select Target Language",
        list(languages.keys()),
        index=1
    )

# Input text
input_text = st.text_area(
    "Enter text to translate:",
    height=150,
    placeholder="Type your text here..."
)

# Translation button
if st.button("Translate"):

    if input_text.strip():

        try:
            translator = MyMemoryTranslator(
                source=languages[source_language],
                target=languages[target_language]
            )

            translated_text = translator.translate(input_text)

            st.success("Translation completed!")
            st.subheader("Translated Text")
            st.write(translated_text)

        except Exception as error:
            st.error(f"Translation failed: {error}")

    else:
        st.warning("Please enter some text first.")

st.divider()
st.caption("Developed by Bhakti Magar")
