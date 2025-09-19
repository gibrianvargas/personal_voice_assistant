import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv("AI_VA.env")

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")

print("AGENT_ID:", AGENT_ID)
print("API_KEY:", API_KEY)

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.types import ConversationConfig

user_name = "Gib"
schedule = "Run Club at 7:30 at Memorial Park; Japanese Lessons at 9:00"
prompt = f"You are a helpful assistant. Your interlocutor has the following schedule: {schedule}."
first_message = f"Hi there {user_name}, how can I help?"

conversation_override = {
    "agent": {
        "prompt": {
            "prompt": prompt,
        },
        "first_message": first_message,
    },
}

config = ConversationConfig(
	user_id="gib_test",	
    	conversation_config_override=conversation_override,
    	extra_body={},
    	dynamic_variables={},
)

client = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    client,
    AGENT_ID,
    config=config,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
)

print("Starting conversation... (Press Ctrl+C to stop)")
conversation.start_session()
