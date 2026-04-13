import streamlit as st
import openai

# ---------------- SETTINGS ----------------
st.set_page_config(page_title="AI Study Assistant", page_icon="📚")

st.title("📚 AI Study Assistant")
st.write("Ask questions, summarize notes, and generate MCQs!")

# ---------------- API KEY ----------------
openai.api_key = st.text_input("Enter your OpenAI API Key", type="password")

# ---------------- MENU ----------------
option = st.sidebar.selectbox(
    "Choose Feature",
    ["Ask Question", "Summarize Notes", "Generate MCQs"]
)

# ---------------- FUNCTION ----------------
def get_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]

# ---------------- FEATURE 1: ASK QUESTION ----------------
if option == "Ask Question":
    st.header("❓ Ask Anything")

    question = st.text_area("Enter your question")

    if st.button("Get Answer"):
        if openai.api_key and question:
            with st.spinner("Thinking..."):
                answer = get_response(question)
                st.success(answer)
        else:
            st.warning("Please enter API key and question")

# ---------------- FEATURE 2: SUMMARIZE ----------------
elif option == "Summarize Notes":
    st.header("📝 Summarize Notes")

    notes = st.text_area("Paste your notes")

    if st.button("Summarize"):
        if openai.api_key and notes:
            with st.spinner("Summarizing..."):
                prompt = f"Summarize this in simple points:\n{notes}"
                summary = get_response(prompt)
                st.success(summary)
        else:
            st.warning("Please enter API key and notes")

# ---------------- FEATURE 3: MCQ GENERATOR ----------------
elif option == "Generate MCQs":
    st.header("🧠 MCQ Generator")

    topic = st.text_input("Enter topic (e.g., DBMS, AI, Networking)")
    num = st.slider("Number of questions", 1, 10, 5)

    if st.button("Generate MCQs"):
        if openai.api_key and topic:
            with st.spinner("Generating MCQs..."):
                prompt = f"Generate {num} multiple choice questions with 4 options and correct answers on topic: {topic}"
                mcqs = get_response(prompt)
                st.success(mcqs)
        else:
            st.warning("Please enter API key and topic")