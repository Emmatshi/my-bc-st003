import streamlit as st
from my_bc_st003.generator import generate_blog_post

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Blog Post Generator",
    layout="wide",
)

# -----------------------------
# Safety guard for API key
# -----------------------------
if "OPENAI_API_KEY" not in st.secrets:
    st.error(
        "Missing OpenAI API key.\n\n"
        "- Local: add it to `.streamlit/secrets.toml`\n"
        "- Cloud: add it in App Settings → Secrets"
    )
    st.stop()

# -----------------------------
# Sidebar controls
# -----------------------------
st.sidebar.header("Generation Settings")

tone = st.sidebar.selectbox(
    "Tone",
    ["Professional", "Casual", "Technical", "Friendly"],
)

length = st.sidebar.selectbox(
    "Length",
    ["Short", "Medium", "Long"],
)

style = st.sidebar.selectbox(
    "Style",
    ["Blog", "Article", "Tutorial"],
)

# -----------------------------
# Main UI
# -----------------------------
st.title("📝 Blog Post Generator")
st.caption("Generate structured blog posts using an AI model")

topic = st.text_input(
    "Enter a blog topic",
    placeholder="e.g. How AI is transforming software development",
)

# -----------------------------
# Action buttons
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    generate_clicked = st.button(
        "✨ Generate",
        use_container_width=True,
        disabled=not topic.strip(),
    )

with col2:
    reset_clicked = st.button(
        "🔄 Reset",
        use_container_width=True,
    )

# -----------------------------
# Reset logic
# -----------------------------
if reset_clicked:
    st.session_state.pop("result", None)
    st.experimental_rerun()

# -----------------------------
# Generation logic
# -----------------------------
if generate_clicked:
    with st.spinner("Generating blog post..."):
        result = generate_blog_post(
            topic=topic,
            tone=tone,
            length=length,
            style=style,
        )
        st.session_state["result"] = result

# -----------------------------
# Output section
# -----------------------------
if "result" in st.session_state:
    st.subheader("📝 Generated Blog Post")
    st.write(st.session_state["result"])
else:
    st.info("Generated blog content will appear here.")
