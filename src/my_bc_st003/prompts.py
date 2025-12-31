from langchain_core.prompts import PromptTemplate

BLOG_PROMPT = PromptTemplate.from_template(
    "Write a blog post about {topic}"
)



