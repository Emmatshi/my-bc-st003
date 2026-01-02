# my-bc-st003

## 🚀 Live App

👉 **Try it here:** https://my-bc-st003-wa9ovfgcqeg8j3uqdrjtnw.streamlit.app/

## 📝 Blog Post Generator

A Streamlit app that generates blog posts using OpenAI and LangChain.
Users can control tone, length, and writing style from the UI.

## 🧱 Architecture

````mermaid
flowchart TD
    User[User Browser] -->|Input Topic & Options| StreamlitUI[Streamlit UI<br/>main.py]

    StreamlitUI --> Generator[Generator Logic<br/>generator.py]
    Generator --> Prompt[Prompt Template<br/>prompts.py]
    Generator --> LLM[LLM Client<br/>llm.py]

    LLM -->|API Call| OpenAI[OpenAI API]
    OpenAI -->|Response| LLM
    LLM --> Generator
    Generator --> StreamlitUI

    StreamlitUI -->|Render Output| User

✅ GitHub will render this as a **visual diagram**
✅ No external tools needed
✅ Clean and professional

---

## STEP 4 — (Optional) Add a short explanation

Right below the diagram, you can add:

```md
**Flow summary:**
1. The user enters a topic and selects options in the Streamlit UI.
2. The UI calls the generator logic.
3. Prompts are built dynamically based on user input.
4. The LLM client sends the prompt to OpenAI.
5. The generated content is returned and rendered in the UI.

## 🏃‍♂️ Run Locally
### Prerequisites

- Python 3.11
- Git
- Poetry
- An OpenAI API key

Optional but recommended:
- pyenv (to manage Python versions)

---





````
