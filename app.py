import streamlit as st
import random

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="AI Study Assistant", page_icon="📚")

st.title("📚 AI Study Assistant (Pure Streamlit)")
st.write("Offline • No API • No extra libraries")

# ---------------- MENU ----------------
menu = st.sidebar.selectbox(
    "Choose Feature",
    ["Ask Question", "Summarize Notes", "Generate MCQs"]
)

# ---------------- FEATURE 1: Q&A ----------------
def simple_qa(question):
    q = question.lower()

    if "python" in q:
        return "Python is a high-level programming language used in AI, web development, and data science."
    elif "dbms" in q or "database" in q:
        return "DBMS is software that manages databases and allows users to store, retrieve, and update data."
    elif "ai" in q:
        return "Artificial Intelligence allows machines to learn and make decisions like humans."
    elif "network" in q:
        return "A network connects computers to share data and resources."
    elif "software" in q:
        return "Software is a set of instructions that tells a computer what to do."
    else:
        return "I don't know this yet, but I'm learning! 😊"


if menu == "Ask Question":
    st.header("❓ Ask Question")

    question = st.text_input("Enter your question")

    if st.button("Get Answer"):
        if question:
            st.success(simple_qa(question))
        else:
            st.warning("Please enter a question")


# ---------------- FEATURE 2: SUMMARIZER ----------------
def summarize_text(text):
    sentences = text.split(".")
    
    summary = ""
    count = 0

    for s in sentences:
        if len(s.strip()) > 20:
            summary += s.strip() + ". "
            count += 1
        if count == 2:
            break

    if summary == "":
        return "Not enough content to summarize."
    return summary


if menu == "Summarize Notes":
    st.header("📝 Summarize Notes")

    text = st.text_area("Paste your notes")

    if st.button("Summarize"):
        if text:
            st.success(summarize_text(text))
        else:
            st.warning("Please enter notes")


# ---------------- FEATURE 3: MCQ GENERATOR ----------------
def generate_mcqs(topic, n):
    questions = [
        f"What is {topic}?",
        f"Which is a feature of {topic}?",
        f"Why is {topic} important?",
        f"Which field uses {topic}?",
    ]

    options = ["A", "B", "C", "D"]
    output = ""

    for i in range(n):
        q = random.choice(questions)
        output += f"\nQ{i+1}. {q}\n"

        for opt in options:
            output += f"{opt}. Option {opt}\n"

        output += f"Answer: {random.choice(options)}\n"

    return output


if menu == "Generate MCQs":
    st.header("🧠 MCQ Generator")

    topic = st.text_input("Enter topic")
    num = st.slider("Number of questions", 1, 10, 5)

    if st.button("Generate"):
        if topic:
            st.text(generate_mcqs(topic, num))
        else:
            st.warning("Please enter a topic")
