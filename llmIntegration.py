from config import client
from google.genai import types

def call_genai_llm(prompt: str) -> str:
    # import pdb; pdb.set_trace()
    """Generates a meaningful contextual response using Gemini."""
    if not client:
        return " Encountered an integration issue with my Gemini module..."
        
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are a clear, efficient Voice Agentic AI Assistant. Keep outputs conversational, helpful, and concise.",
                max_output_tokens=150,
                temperature=0.7
            )
        )
        return response.text.strip()
    except Exception as e:
        return f"Trouble.....connecting to my AI module. Error details: {str(e)}"

# r=call_genai_llm("what is weather")        
# print(r)