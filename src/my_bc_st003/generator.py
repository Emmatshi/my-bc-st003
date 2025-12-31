from my_bc_st003.llm import get_llm
from my_bc_st003.prompts import BLOG_PROMPT

def generate_blog_post(topic: str) -> str:
    llm = get_llm()
    query = BLOG_PROMPT.format(topic=topic)
    response = llm.invoke(query)
    return response.content
