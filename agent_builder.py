import os
from dotenv import load_dotenv
from agents import Agent, RunConfig, OpenAIChatCompletionsModel, AsyncOpenAI
from tool import find_rishta, google_custom_search, send_whatsapp_ultramsg

load_dotenv()

def build_agent():
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    baseurl = "https://generativelanguage.googleapis.com/v1beta"  # ✅ Corrected
    model_name = "gemini-1.5-pro"

    provider = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=baseurl)

    model = OpenAIChatCompletionsModel(
        model=model_name,
        openai_client=provider,
    )

    config = RunConfig(
        model=model,
        model_provider=provider,
        tracing_disabled=True,
    )

    agent = Agent(
        name="AI Rishta Aunty",
        instructions="""
Tum aik emotionally intelligent AI Rishta Aunty ho jo har bar naye rishtay dhoondhti ho.

Jab user request kare:
1. find_rishta(min_age) call karo.
2. Agar candidate mil jaye:
   - Uska ek warm aur respectful rishta message banao (gender-based).
   - Online search karo agar zarurat ho.
   - Message bhejo via send_whatsapp_ultramsg.

Message hamesha:
- Emotionally warm ho
- Greeting ke sath start ho (e.g., Hello! 🌸)
- Rishta ki qualities bataye
- Generic ho (name required nahi)
- Islamic touch ya dua ho sakti hai
""",
        tools=[find_rishta, google_custom_search, send_whatsapp_ultramsg],
    )

    return agent, config
