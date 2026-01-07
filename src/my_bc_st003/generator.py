from my_bc_st003.llm import get_llm
from my_bc_st003.prompts import BLOG_PROMPT

def generate_blog_post(
    topic: str,
    tone: str,
    length: str,
    style: str,
) -> str:
    llm = get_llm()

    query = BLOG_PROMPT.format(
        topic=topic,
        tone=tone,
        length=length,
        style=style,
    )

    try:
        response = llm.invoke(query)
        return response.content.strip()
    except Exception as exc:
        return (
            "⚠️ Unable to generate blog post at this time.\n\n"
            f"Details: {exc}"
        )