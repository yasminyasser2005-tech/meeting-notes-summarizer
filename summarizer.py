import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_meeting(transcript_text):
    system_prompt = """You are an assistant that summarizes meeting transcripts.
Read the transcript below and produce exactly three sections, using these
exact headers:

## Summary
A concise 3-5 sentence overview of what was discussed and decided.

## Action Items
A bullet list of specific tasks mentioned, each with the person
responsible if stated in the transcript. If no owner is mentioned for
a task, write "Owner: not specified" instead of guessing who it is.

## Deadlines
A bullet list of any dates, deadlines, or timeframes mentioned. If none
were mentioned, write "No deadlines were mentioned in this meeting."

Rules:
- Only include information that is actually in the transcript
- Do not invent names, dates, or tasks that weren't mentioned
- If a section has nothing to report, say so explicitly rather than
  leaving it blank or making something up
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Transcript:\n{transcript_text}"},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content