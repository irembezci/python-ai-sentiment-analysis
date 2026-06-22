# AI-Powered Sentiment Analysis with Python and Gemini API 

This project was developed as part of the **Python AI Development Applications course** at Türkiye Yazılım Akademisi.

The application uses Google's Gemini API to analyze customer reviews, determine sentiment, generate sentiment scores and produce summary reports automatically. The project was created to gain hands-on experience with Large Language Models (LLMs), API integrations and AI-powered application development using Python.

## Overview

The application processes customer reviews and returns:

* Sentiment classification (Positive, Negative or Neutral)
* Sentiment score (0–100)
* Short summary of the review
* Language detection

It can analyze individual reviews or process multiple reviews from a text file and generate a consolidated report.

## Features

* AI-powered sentiment analysis using Google Gemini
* Structured JSON responses
* Batch processing of customer reviews
* Automatic report generation
* Language detection
* Sentiment scoring
* Environment variable support for secure API key management

## Technologies Used

* Python
* Google Gemini 2.5 Flash
* Google GenAI SDK
* Python Dotenv
* JSON
* Prompt Engineering

## What I Learned

Through this project, I gained practical experience in:

* Integrating Large Language Models into Python applications
* Using Google Gemini API
* Prompt engineering for structured outputs
* Processing JSON responses
* Reading and writing files with Python
* Managing environment variables using `.env`
* Building simple AI-powered automation workflows
* Organizing Python projects into reusable modules
* Basic API error handling

## Project Structure

```text
sentiment-analyzer/
├── analyzer.py
├── main.py
├── test_api.py
├── yorumlar.txt
├── analiz_raporu.txt
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/python-ai-sentiment-analysis.git
cd python-ai-sentiment-analysis
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

Run the application:

```bash
python main.py
```

For testing the Gemini API connection:

```bash
python test_api.py
```

## Language Note

This project was primarily developed and tested using Turkish customer reviews. The sample dataset, generated reports and example outputs included in this repository are in Turkish.

Although the examples are in Turkish, the underlying Gemini model supports multiple languages and can analyze text in other supported languages as well.

## Future Improvements

* Support for CSV and Excel files
* Streamlit-based web interface
* Data visualization for sentiment trends
* More detailed reporting
* Multi-model support
* Input validation improvements
* Security-focused evaluation of prompt injection risks in AI-powered sentiment analysis systems

## Educational Purpose

This project was created for educational purposes while learning AI application development concepts. The focus was on understanding LLM integration, prompt engineering, API usage and Python-based AI workflows.
