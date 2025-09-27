# Nestlé HR Assistant

A conversational AI chatbot that helps employees with HR-related queries using PDF document information.

## Features

- PDF document processing and text extraction
- Conversational interface using Gradio
- OpenAI GPT-3.5 integration for natural language understanding
- Document chunking and vector storage for efficient retrieval
- Real-time responses to HR-related queries

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

4. Place your HR policy documents in PDF format in the `data` folder.

## Usage

1. Run the application:
```bash
python app.py
```

2. Open the provided URL in your web browser to access the chat interface.

3. Start asking HR-related questions!

## Example Questions

- What are Nestlé's core values?
- How do I apply for leave?
- What is the performance review process?
- Tell me about the employee benefits package

## Note

Make sure to keep your HR documents up to date in the `data` folder to provide accurate information to employees.