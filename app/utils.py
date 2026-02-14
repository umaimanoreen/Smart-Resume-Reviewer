import os
import openai
from pypdf import PdfReader
from docx import Document

def extract_text(filepath, file_ext):
    """Extracts text from PDF or DOCX files."""
    text = ""
    try:
        if file_ext == 'pdf':
            reader = PdfReader(filepath)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        elif file_ext == 'docx':
            doc = Document(filepath)
            for para in doc.paragraphs:
                text += para.text + "\n"
        elif file_ext == 'txt':
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
    except Exception as e:
        print(f"Error extracting text: {e}")
        return None
        
    return text.strip()

def get_ai_response(user_msg, resume_context=""):
    """Generates AI response using OpenAI."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "System Error: OpenAI API Key is missing. Please check .env file."
        
    openai.api_key = api_key
    
    system_prompt = "You are an expert Resume Reviewer and Career Coach. Help the user improve their resume."
    if resume_context:
        system_prompt += f"\n\nHere is the content of the user's resume:\n{resume_context}\n\nAnalyze this resume content to answer the user's questions. Be specific, constructive, and professional."
    else:
        system_prompt += "\n\nThe user has NOT uploaded a resume yet. Ask them to upload a PDF or DOCX resume so you can review it."

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return "I'm having trouble connecting to the AI brain right now. Please try again."
