import streamlit as st
from tax_qa_local import get_answer

st.set_page_config(page_title="💼 Tax Query Chatbot", layout="wide")
st.title("💼 Tax Query Chatbot (Local RAG + LangChain)")

st.markdown("""
Welcome 👋  
This chatbot answers questions about **Indian Income Tax Laws** using your local PDFs and open-source models.
""")

user_query = st.text_input("🔍 Ask your tax question:")

if st.button("Get Answer") or user_query:
    if not user_query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Analyzing your question..."):
            try:
                answer = get_answer(user_query)
                st.success("✅ Answer:")
                st.write(answer)
            except Exception as e:
                st.error(f"⚠️ Error: {e}")
