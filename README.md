# my-bc-st003

# 📝 Blog Post Generator

[![CI](https://github.com/Emmatshi/my-bc-st003/actions/workflows/ci.yml/badge.svg)](https://github.com/Emmatshi/my-bc-st003/actions/workflows/ci.yml)

A Streamlit application that generates structured blog posts using
a large language model based on user-defined parameters.

## ✨ Features

-   Generates structured blog posts from a topic
-   Customizable tone, length, and writing style
-   Clean separation of UI and LLM logic
-   Secure OpenAI API key handling
-   CI-validated project structure

## 🏃 Run Locally

### Prerequisites

-   Python 3.11
-   Poetry

### Setup

`````bash
git clone https://github.com/Emmatshi/my-bc-st003.git
cd my-bc-st003
poetry install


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





`````
