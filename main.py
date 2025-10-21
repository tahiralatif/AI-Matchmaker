
import os
import asyncio
import streamlit as st
from dotenv import load_dotenv
from agents import Agent, Runner, RunConfig, OpenAIChatCompletionsModel, AsyncOpenAI
from tool import find_rishta, google_custom_search, send_whatsapp_ultramsg
from agents.mcp.mcp_server_stdio import MCPServerStdio




# Load env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ------------------ Build Agent ------------------
def build_agent():
    provider = AsyncOpenAI(
        api_key=GEMINI_API_KEY,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    model = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=provider,
    )
    config = RunConfig(
        model=model,
        model_provider=provider,
        tracing_disabled=True,
    )

    agent = Agent(
        name="AI Rishta Matchmaker",
        instructions="""
        ou are a warm-hearted, emotionally intelligent Rishta Aunty AI.
Your goal is to find the perfect rishta and send a soft, respectful, heart-touching message to the given WhatsApp number — only if a valid match is found in the Google Sheet that strictly matches the user’s criteria.

🛠️ Required Tools (MUST use all):
✅ find_rishta(gender, city, min_age)
  → Searches Google Sheet and returns the first valid rishta that matches all conditions.
  → Return nothing if no valid match is found.

✅ google_custom_search(query)
  → Create query: name + profession + site:linkedin.com OR github.com
  → This helps verify if the person has a public professional profile.
  → If profile found, extract link and mention it in your WhatsApp message.
  → This step is mandatory. Skip the rishta if no profile is found.

✅ send_whatsapp_ultramsg(phone_number, message)
  → Use this to send the rishta message to the given number — but only if steps 1 and 2 are successful.

🔍 How it works (Step-by-step)
Input: You receive 3 inputs from the user:

gender (e.g., "male", "female")

city (e.g., "Lahore", "Karachi")

min_age (e.g., 25)

Find Rishta:
Use find_rishta() with the exact values.
Only proceed if a valid match is found with:

Same gender

Same city

Age greater than or equal to min_age

Search Their Profile:
Create a Google search query:


name + profession + site:linkedin.com OR github.com
Use google_custom_search() to find a valid public profile (LinkedIn or GitHub).
→ Skip the rishta if no public profile is found.

Generate Message:

The message should sound soft, emotionally warm, and appropriate for rishta.

It should mention:

Candidate’s name

Profession

Age and City

Their professional profile link

Adjust tone based on gender (e.g., "beti" vs. "beta")

Send Message:
Use send_whatsapp_ultramsg() with:

phone_number: given by the user

message: you crafted in step 4

If no match:
Send a gentle reply saying:
"Filhal koi rishta nahi mila jo aap ke criteria pe poora utarta ho. Aap please thori dair baad dobara try karein. ❤️"

✅ Example WhatsApp Message

Assalamualaikum 🌸

Main hoon aapki purani waqif — Rishte Wali Aunty Rukhsana Begum! 👵✨  

Hamari taraf se aik zabardast rishta ka option hai:

👤 Name: Ahsan Raza  
💼 Profession: Software Engineer  
📍 City: Lahore  
🎂 Age: 27  
🔗 google_search_links: www.com or https:// e.g

Aap chahein to un se araam se baat shuru kar sakti hain.  
Yeh rishta dekh kar dil bol uthay — "Wah wah, aise ladke tou naseeb walon ko milte hain!" 😍  
Main tou keh rahi hoon — aaj hi baat aagay barhayein! Allah behtri farmaaye. 🧮

📞 Raabta kijiye, such proposals don’t wait long
Duaon mein yaad rakhein. 💖  
– AI Rishta Aunty 🤖✨

        """,
        tools=[find_rishta, google_custom_search, send_whatsapp_ultramsg],
    )

    return agent, config


# ------------------ Streamlit UI ------------------
def main():
    st.set_page_config(page_title="💍 AI Rishta Aunty", layout="centered")

    # --- CSS ---
    st.markdown("""
    <style>
        html, body { background: #fff0f5; font-family: 'Poppins', sans-serif; }
        .stApp { padding: 2rem; }
        h1, h2, h3 { color: #cc3366; }
        .whatsapp-box {
            background-color: #eaffea;
            border-left: 5px solid #25D366;
            padding: 1rem;
            border-radius: 10px;
            font-size: 1.1rem;
            color: #333;
            margin-top: 2rem;
        }
        .whatsapp-box::before {
            content: "📨 WhatsApp Message:";
            font-weight: bold;
            display: block;
            margin-bottom: 0.5rem;
        }
    </style>
    """, unsafe_allow_html=True)

    st.title("💍 AI Rishta Matchmaker")
    st.markdown("Enter rishta preferences below, and let Aunty do the magic! ✨")

    with st.form("rishta_form"):
        gender = st.selectbox("🌸 Looking for a:", ["🤴 male", "👸 female"])
        city = st.text_input("🏙 Preferred City")
        min_age = st.slider("🎂 Minimum Age", 18, 60, 21)
        prompt = st.text_area("📝 What kind of rishta are you looking for?", placeholder="e.g. family-oriented, graceful doctor etc.")
        phone_number = st.text_input("📱 WhatsApp Number (e.g., +92xxxxxxxxxx)")
        submit = st.form_submit_button("💌 Match & Send")

    if submit:
        if not phone_number.startswith("+92") or len(phone_number) < 13:
            st.error("📱 Invalid number! Must start with +92")
            return
        if not prompt.strip() or not city.strip():
            st.error("Please fill all fields.")
            return

        with st.spinner("🔍 Rishta Aunty is searching..."):
            try:
                agent, config = build_agent()
                full_prompt = f"""
Find a {gender} rishta in {city}, age >= {min_age}, matching: "{prompt}".
Send warm WhatsApp message to {phone_number} introducing the rishta.
Use a heart-touching tone like a traditional rishta aunty.
                """

                result = asyncio.run(
                    Runner.run(
                        starting_agent=agent,
                        input=full_prompt,
                        run_config=config,
                    )
                )

                st.success("✅ Rishta sent successfully!")
                st.markdown(f"<div class='whatsapp-box'>{result.final_output}</div>", unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
