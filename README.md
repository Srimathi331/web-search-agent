# Website Search Agent
**Live demo:** https://srimathi-web-search-agent.streamlit.app
**Demo video:** https://drive.google.com/file/d/148vkfpzfieeNttWckdY16X4-LwJG33Bf/view?usp=drive_link


A plain chatbot only knows its training data. This agent searches the live web
and answers with source links.
![Screenshot](screenshot.png)

## Features
- The model decides when to search and how recent the pages must be
- Cited answers, or schema-validated JSON
- Widens the time range when no readable page is found
- Clear messages for wrong keys, rate limits and used-up credits

## Tech stack
Python, Firecrawl, Groq (gpt-oss-120b), Pydantic, Streamlit

## How to run
1. `pip install -r requirements.txt`
2. Create a `.env` file with `FIRECRAWL_API_KEY` and `GROQ_API_KEY`
3. `python -m streamlit run app.py`

## What broke and how I fixed it
The agent returned 2024 internships in 2026. The model was adding "2024" to
its search query. I told it not to add years and added a time filter.

## What I would improve next
- Prefer company sites and job portals over social media posts
- Filter out roles that don't match the question
- Check that each opening is still open
