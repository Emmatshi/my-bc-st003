import streamlit as st

st.title("📝 Blog Post Generator")
st.caption("Generate structured blog posts using an AI model")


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

if "result" not in st.session_state:
    st.session_state.result = ""

col1, col2 = st.columns(2)

with col1:
    if st.button("Generate ✨"):
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Generating your blog post..."):
                st.session_state.result = generate_blog_post(
                    topic=topic,
                    tone=tone.lower(),
                    length=length.lower(),
                    style=style.lower(),
                )

with col2:
    if st.button("Reset 🔄"):
        st.session_state.topic_input = ""
        st.session_state.result = ""

        
if st.session_state.result:
    st.markdown(st.session_state.result)


    


