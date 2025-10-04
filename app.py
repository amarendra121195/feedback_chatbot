import streamlit as st
from langchain_openai import ChatOpenAI  # use openai LLM
from langchain.prompts import ChatPromptTemplate


from dotenv import load_dotenv
load_dotenv()


# Page settings
st.set_page_config(page_title="Feedback Chatbot", page_icon=" ", layout="centered")

st.title("Feedback Chatbot")
st.write("Type your feedback and I'll explain whether it's positive or negative.")

# LLM setup (replace with your API key or environment variable)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# Prompt for the model
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sentiment analysis assistant. Analyze if feedback is positive or negative."),
    ("human", "Here is the feedback: {feedback}. "
              "Explain clearly why this is positive, negative, or neutral feedback.")
])

# Input box
user_input = st.text_input("Your feedback:")

if st.button("Analyze"):
    if user_input.strip():
        # Generate explanation
        chain = prompt | llm
        response = chain.invoke({"feedback": user_input})
        
        st.markdown("### Analysis")
        st.write(response.content)
    else:
        st.warning("Please enter some feedback.")
