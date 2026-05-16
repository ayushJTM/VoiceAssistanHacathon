import re

def parse_entities_and_intent(text: str) -> dict:
    """Uses RegEx to extract entities and map command intents[cite: 15, 28, 38]."""
    text_lower = text.lower()
    
    # Extensive RegEx Formats [cite: 27]
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'  # Email IDs [cite: 34]
    phone_pattern = r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b'              # Phone numbers [cite: 36]
    date_pattern = r'\b\d{4}[-/]\d{2}[-/]\d{2}\b|\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b' # Dates [cite: 32]
    
    entities = {
        "emails": re.findall(email_pattern, text),
        "phones": re.findall(phone_pattern, text),
        "dates": re.findall(date_pattern, text),
        "greetings": bool(re.search(r'\b(hello|hi|hey|greetings|good morning|good afternoon)\b', text_lower)) # Greetings [cite: 30]
    }
    
    # Conditional Routing Logic via Patterns [cite: 40, 62]
    if re.search(r'\b(show|display|list|what are)\b.*\b(task|todo|tasks)\b', text_lower): # "Show today's tasks" [cite: 64]
        intent = "SHOW_TASKS"
    elif re.search(r'\b(save|store|write down|remember)\b.*\b(note|message|text)\b', text_lower): # "Save this note" [cite: 66]
        intent = "SAVE_NOTE"
    elif re.search(r'\b(summarize|summary|shorten)\b', text_lower): # "Summarize this message" [cite: 68]
        intent = "SUMMARIZE"
    elif entities["greetings"]:
        intent = "GREETING"
    else:
        intent = "GENERAL_INQUIRY"
        
    return {"intent": intent, "entities": entities}