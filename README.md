# GenAI Customer Support Assistant

A multi-model AI-powered customer support web application built with Python, Flask, LangChain, and IBM watsonx.ai.

The project is based on IBM's guided lab from the "Develop Generative AI Applications: Get Started" course on Coursera.
## Application Preview

![GenAI Customer Support Assistant](demo.png)
## Features

- AI-powered customer support assistant
- Integration with Llama 4, Granite 4, and Mistral
- Dynamic model selection
- Sentiment analysis
- Automatic message summarization
- Structured JSON responses
- Response time measurement
- Input validation and error handling

## Tech Stack

- Python 3.11
- Flask
- LangChain
- IBM watsonx.ai
- Pydantic
- HTML5
- CSS3
- JavaScript
- REST API

## Architecture

User Interface → Flask API → LangChain → LLM → JSON Parsing → Pydantic Validation → Response

## Project Structure

    genai_flask_app/
    ├── app.py
    ├── config.py
    ├── model.py
    ├── capital.py
    ├── llm_test.py
    ├── templates/
    │   └── index.html
    ├── static/
    │   ├── styles.css
    │   └── script.js
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Improvements

- Reusable chat prompt templates
- Explicit Pydantic validation
- Modular model selection
- Improved error handling
- Dependency management

## Development Environment

Developed and tested in IBM Skills Network Cloud IDE.

Running outside this environment requires valid IBM watsonx.ai credentials and project configuration.

## Acknowledgments

Based on IBM's guided project:
"Build Your First GenAI Application The Right Way."

Part of the IBM Generative AI course on Coursera.
