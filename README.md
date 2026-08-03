# Meeting Notes Summarizer

## Problem
Meeting transcripts are long and easy to skim past — specific action 
items and deadlines buried in casual conversation often get missed or 
forgotten.

## Solution
Upload a transcript (PDF, DOCX, or TXT) and get back a structured 
breakdown: a concise summary, a clear list of action items with owners 
where mentioned, and any deadlines discussed — grounded strictly in 
what was actually said.

## Architecture
Single-step prompt engineering: transcript text is extracted, then 
passed to an LLM with a system prompt that enforces structured output 
(fixed section headers) and explicit anti-fabrication rules for each 
section.

## Key design decisions
- Structured, consistent output sections rather than one free-form 
  summary, making results easy to scan and reliably parseable
- Explicit instruction to say "not specified" or "none mentioned" 
  rather than inventing an owner, date, or task that wasn't actually 
  in the transcript
- Low temperature (0.2) since accurate extraction matters more than 
  creative variation for this task

## Tech stack
Python, Streamlit, Groq API (Llama 3.3 70B), pypdf, python-docx

## Demo
[Watch the demo video]https://github.com/yasminyasser2005-tech/meeting-notes-summarizer/raw/refs/heads/main/Screen%20Recording%202026-08-03%20150110.mp4
