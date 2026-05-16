import os
import pyttsx3

def generate_test_wav(filename: str, text_to_speak: str):
    """Generates a perfectly structured PCM WAV file for the assistant to test."""
    print(f"[Generator] Creating '{filename}' speaking: \"{text_to_speak}\"")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 160) # Natural speaking speed
        
        # Save the speech directly into a clean WAV audio track
        engine.save_to_file(text_to_speak, filename)
        engine.runAndWait()
        print(f"[Success] Saved {filename} ({os.path.getsize(filename)} bytes)")
    except Exception as e:
        print(f"[Error] Failed to generate {filename}: {e}")

if __name__ == "__main__":
    print("--- Generating Hackathon Voice Assistant Test Files ---")
    
    # Test File 1: Triggers the RegEx SAVE_NOTE intent along with date entity extraction
    generate_test_wav(
        "test_save_note.wav", 
        "Please save this note. Call john tomorrow on 2026-05-20 or email him at john.doe@example.com"
    )
    
    # Test File 2: Triggers the RegEx SHOW_TASKS intent
    generate_test_wav(
        "test_show_tasks.wav", 
        "What are my current tasks? Please display my todo list."
    )
    
    # Test File 3: Triggers the GENERAL_INQUIRY intent (Routes directly to Gemini)
    generate_test_wav(
        "test_gemini_query.wav", 
        "Why is sky blue and how do clouds form?"
    )
    
    print("\n[Done] All testing tracks ready! Swap any of these files to 'live_input.wav' to test.")