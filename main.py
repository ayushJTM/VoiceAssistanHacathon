import sys
from voiceTextProcessing import listen_to_user, speak_response
from processTextPatternMatch import parse_entities_and_intent
from llmIntegration import call_genai_llm
from dataStorage import log_conversation, read_and_sort_tasks, save_local_note

def handle_agentic_workflow(text: str, analysis: dict) -> str:
    """Routes requests and runs conditional logic based on detected intent."""
    intent = analysis["intent"]

    # Context processing and routing
    if intent == "GREETING":
        return "Hello! I am your Voice Agentic AI Assistant. How can I assist your workflow today?"

    elif intent == "SHOW_TASKS":
        return read_and_sort_tasks()

    elif intent == "SAVE_NOTE":
        return save_local_note(text, analysis)

    elif intent == "SUMMARIZE":
        # Orchestrate LLM agent task conditionally
        return call_genai_llm(f"Provide a brief, single-sentence summary of the following text: {text}")

    else:  # GENERAL_INQUIRY
        return call_genai_llm(text)


def main():
    print("==================================================")
    print("  Voice Agentic AI Assistant System Initialized   ")
    print("==================================================")
    speak_response("Voice systems initialized successfully.")

    while True:
        try:
            # 1. Voice Capture Input
            user_text = listen_to_user()

            # Boundary guard — skip empty inputs
            if not user_text.strip():
                continue

            # Graceful shutdown command
            if "exit system" in user_text.lower() or "stop assistant" in user_text.lower():
                speak_response("Shutting down helper modules. Goodbye!")
                break

            # 2. Text Pattern Matching Classification & Entity Extraction
            # import pdb; pdb.set_trace()
            analysis = parse_entities_and_intent(user_text)

            # 3. Agentic Workflow Management & Conditional Routing
            ai_response = handle_agentic_workflow(user_text, analysis)

            # 4. Synthesized Voice Callback Output
            speak_response(ai_response)

            # 5. Long-Term Logging File Storage
            log_conversation(user_text, ai_response, analysis["intent"])

        except KeyboardInterrupt:
            print("\n[System] Execution interrupted manually.")
            speak_response("Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"[Runtime Fault Protection]: {e}")


if __name__ == "__main__":
    main()