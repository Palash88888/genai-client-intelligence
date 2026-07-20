import streamlit as st
from llm import analyze_conversation

st.set_page_config(page_title="GenAI Client Intelligence")

st.title("🏥 GenAI Client Intelligence")

uploaded_file = st.file_uploader(
    "Upload Conversation",
    type=["txt"]
)

if uploaded_file:

    conversation = uploaded_file.read().decode("utf-8")

    st.text_area(
        "Conversation",
        conversation,
        height=250
    )

    if st.button("Analyze Conversation"):

        with st.spinner("Analyzing..."):

            result = analyze_conversation(conversation)

        st.markdown(result)

        col1,col2,col3 = st.columns(3)

        col1.button("✅ Approve")

        col2.button("✏ Edit")

        col3.button("❌ Reject")