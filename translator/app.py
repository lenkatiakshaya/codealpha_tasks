
import streamlit as st
from translator import translate_text

# Page configuration
st.set_page_config(
    page_title="Lingua AI Translator",
    page_icon="🌐",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101827, #202e46);
    color: white;
}

h1 {
    text-align: center;
    color: #64d8ff;
    font-size: 42px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
}

textarea {
    background-color: #ffffff !important;
    color: #111827 !important;
    border-radius: 12px !important;
}

.stButton > button {
    background-color: #00a8e8;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 45px;
    font-size: 18px;
    border: none;
}

.stButton > button:hover {
    background-color: #0077b6;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Application heading
st.markdown(
    "<h1>🌐 Lingua AI Translator</h1>",
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Break language barriers with AI-powered translation</p>',
    unsafe_allow_html=True
)

st.write("")

# Language selection
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Korean": "ko",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it"
}

col1, col2 = st.columns(2)

with col1:
    st.subheader("Source Language")
    source_language = st.selectbox(
        "Translate from",
        ["Auto Detect"] + list(languages.keys())
    )

with col2:
    st.subheader("Target Language")
    target_language = st.selectbox(
        "Translate to",
        list(languages.keys()),
        index=0
    )

# Input text
st.subheader("Enter Your Text")

input_text = st.text_area(
    "Type or paste your text here",
    height=160,
    placeholder="Enter text to translate..."
)

# Translation button
if st.button("🚀 Translate Now"):

    if not input_text.strip():
        st.warning("Please enter some text first.")

    else:
        source_code = (
            "auto"
            if source_language == "Auto Detect"
            else languages[source_language]
        )

        target_code = languages[target_language]

        if source_code == target_code:
            st.warning("Source and target languages must be different.")

        else:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    target_code,
                    source_code
                )

            if result.startswith("Translation Error:"):
                st.error(result)

            else:
                st.success("Translation Completed!")

                st.subheader("Translated Text")

                st.text_area(
                    "Your Translation",
                    value=result,
                    height=160
                )

                st.download_button(
                    label="📥 Download Translation",
                    data=result,
                    file_name="translated_text.txt",
                    mime="text/plain"
                )

# Footer
st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#94a3b8;'>"
    "Developed using Python, Streamlit and Google Translate"
    "</p>",
    unsafe_allow_html=True
)
