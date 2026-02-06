# LLM Support Debug Lab (OpenAI API)

A small lab project that reproduces common LLM support scenarios using the OpenAI API, with structured logging and support-style case writeups.

## Case 1 — Response Variability
Measures how model output diversity changes with temperature using repeated runs and JSONL logging.

## Files
- case1_variance.py — experiment runner
- summarize_case1.py — log analysis
- support_cases/ — support-style writeups

## Run

Create `.env` file:

OPENAI_API_KEY=your_key_here

Install dependencies:

pip install openai python-dotenv pandas

Run experiment:

python case1_variance.py
python summarize_case1.py

## Notes
This lab was built with guided technical assistance and documentation references. Experiments and analysis were executed and interpreted directly by the author.
