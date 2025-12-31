from langchain_core.prompts import PromptTemplate

BLOG_PROMPT = PromptTemplate.from_template(
  """
    Write a {length} {style} blog post in a {tone} tone about the following topic:

Topic:
{topic}

Guidelines:
- Use clear headings
- Use bullet points where appropriate
- End with a short conclusion
"""
)



