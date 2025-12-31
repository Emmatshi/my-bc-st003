import streamlit as st
from my_bc_st003.generator import generate_blog_post

st.set_page_config(page_title="my-bc-st003", layout="wide")
st.title("my-bc-st003")

topic = st.text_input("Enter a blog topic")

if st.button("Generate"):
    if not topic.strip():
        st.warning("Please enter a topic")
    else:
        with st.spinner("Generating blog post..."):
            result = generate_blog_post(topic)
            st.markdown(result)

