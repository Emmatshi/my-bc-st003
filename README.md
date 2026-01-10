# 📝 Blog Post Generator

[![CI](https://github.com/Emmatshi/my-bc-st003/actions/workflows/ci.yml/badge.svg)](https://github.com/Emmatshi/my-bc-st003/actions/workflows/ci.yml)

A Streamlit application that generates structured blog posts using
a large language model based on user-defined parameters.

---

## ✨ Features

-   Generates structured blog posts from a topic
-   Customizable tone, length, and writing style
-   Clean separation of UI and LLM logic
-   Secure OpenAI API key handling
-   CI-validated project structure

---

## 🏗 Architecture

This application follows a simple, template-aligned architecture:

-   **`main.py`**  
    Streamlit UI and user interaction

-   **`generator.py`**  
    Core blog generation logic

-   **`prompts.py`**  
    Prompt templates and formatting

-   **`llm.py`**  
    Centralized LLM client configuration

Secrets (API keys) are managed via Streamlit’s `secrets.toml` system.

---

## 🏃 Run Locally

### Prerequisites

-   Python 3.11
-   Poetry
-   An OpenAI API key

### Setup

```bash
git clone https://github.com/Emmatshi/my-bc-st003.git
cd my-bc-st003
poetry install
```
