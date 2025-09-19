import os
from dotenv import load_dotenv

# Load credentials
load_dotenv("AI_VA.env")

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# Toggle this to False when you want to connect live
SAFE_MODE = True  

print("AGENT_ID:", AGENT_ID)
print("API_KEY:", API_KEY)

if SAFE_MODE:
    print("\n--- SAFE MODE ENABLED ---")
    print("No connection to ElevenLabs. Simulation only.\n")
    while True:
        try:
            user_input = input("[SAFE MODE] You: ")
            if user_input.lower() in ["quit", "exit"]:
                print("Exiting safe mode...")
                break
            print(f"[SAFE MODE] Assistant (simulated): I heard you say '{user_input}'")
        except KeyboardInterrupt:
            print("\nExiting safe mode...")
            break

else:
    client = ElevenLabs(api_key=API_KEY)

    # You can set overrides directly here if you want context, schedule, etc.
    conversation_override = {
        "agent": {
            "prompt": {
                "prompt": "You are a helpful assistant for Gibrian's schedule.",
            },
            "first_message": "Hello Gibrian, how can I help you today?",
        },
    }

    conversation = Conversation(
        client,
        AGENT_ID,
        requires_auth=True,
        audio_interface=DefaultAudioInterface(),
        conversation_config_override=conversation_override,
        extra_body={},
        dynamic_variables={},
    )

    print("Starting live conversation... (Press Ctrl+C to stop)")
    try:
        conversation.start_session(user_id="gib_test")  # user_id required
    except Exception as e:
        print("Error during start_session:", e)

