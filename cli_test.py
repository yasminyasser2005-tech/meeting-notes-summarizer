from document_reader import extract_text
from summarizer import summarize_meeting

file_path = input("Path to transcript file (pdf, docx, or txt): ")
transcript = extract_text(file_path)

print("\n=== MEETING SUMMARY ===\n")
print(summarize_meeting(transcript))