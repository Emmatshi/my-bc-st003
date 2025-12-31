# main.py
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate



st.set_page_config(page_title="my-bc-st003", layout="wide")
st.title("my-bc-st003")
st.write("✅ Streamlit UI is rendering")



llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
)

prompt = PromptTemplate.from_template(
    "Write a blog post about {topic}"
)

def generate_response(topic: str) -> str:
    
        query = prompt.format(topic=topic)
        response = llm.invoke(query)
        return response.content
    
    
topic_text = st.text_input("Enter a topic")
if st.button("Generate"):
    with st.spinner("Generating..."):
        result = generate_response(topic_text)
        st.write(result)




        



