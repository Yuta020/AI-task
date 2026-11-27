# AI Intern Take-Home Assignment

## Project Overview

This project was developed as part of the AI Intern Take-Home Assignment. It demonstrates basic Python programming, data cleaning, natural language processing (NLP), API integration, error handling, prompt engineering, Retrieval-Augmented Generation (RAG), and AI safety concepts.

## Project Structure

```text
ai-task/
│
├── data/
│   ├── support_tickets.json        ← raw input (committed)
│   └── cleaned_tickets.json        ← auto-generated (not committed)
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or above
- pip
- Internet connection for the API integration task

## Setup Instructions

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-intern-takehome
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run

### Part 1: Python Data Cleaning and Basic NLP

Run:

```bash
python task1_nlp_cleaner.py
```

This script:
- Removes duplicate support tickets based on ticket ID.
- Removes empty queries and HTML tags.
- Cleans and tokenizes text.
- Removes common English stop words.
- Counts tickets by category.
- Identifies the top five keywords.
- Saves the processed data to `data/cleaned_tickets.json`.

### Part 2: API Integration and Error Handling

Run:

```bash
python task2_api_client.py
```

This script:
- Sends a GET request to the JSONPlaceholder API.
- Retrieves the first five posts.
- Transforms the API responses into document records.
- Calculates the word count.
- Logs API request status.
- Handles errors and provides fallback mock documents when the API is unavailable.

### Part 3: Prompt Engineering, RAG and AI Safety

Refer to `ANSWERS.md` for the written responses covering:

- HR FAQ assistant prompt design.
- Temperature and Top_p.
- RAG document chunking and overlap.
- Prompt injection attacks and security guardrails.

## Technologies Used

- Python
- Regular Expressions (re)
- JSON
- Collections (Counter)
- Requests
- Logging
- Natural Language Processing (NLP)
- Git and GitHub

## Author

Yuta Maharjan