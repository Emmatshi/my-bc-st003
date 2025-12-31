import streamlit as st
from my_bc_st003.generator import generate_blog_post

st.set_page_config(page_title="my-bc-st003", layout="wide")
st.title("📝 Blog Post Generator")

# --- Sidebar controls ---
st.sidebar.header("Generation Settings")

tone = st.sidebar.selectbox(
    "Tone",
    ["Professional", "Casual", "Friendly", "Persuasive"],
)

length = st.sidebar.selectbox(
    "Length",
    ["Short", "Medium", "Long"],
)

style = st.sidebar.selectbox(
    "Style",
    ["Blog", "Tutorial", "Marketing", "Storytelling"],
)

# --- Main content ---
topic = st.text_input("Enter a blog topic")

if st.button("Generate ✨"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating your blog post..."):
            result = generate_blog_post(
                topic=topic,
                tone=tone.lower(),
                length=length.lower(),
                style=style.lower(),
            )
            st.markdown(result)
if st.button("Clear"):
    st.experimental_rerun()


