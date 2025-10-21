# 💍 AI Rishta Matchmaker

An intelligent matchmaking system that combines traditional rishta culture with modern AI technology. This application helps find potential marriage matches from a Google Sheets database and automatically sends personalized WhatsApp messages to interested parties.

## 🌟 Features

- **Smart Matching**: Searches through a Google Sheets database to find matches based on gender, city, and age criteria
- **Professional Verification**: Automatically searches for LinkedIn/GitHub profiles to verify candidates
- **Automated Messaging**: Sends warm, culturally appropriate WhatsApp messages using UltraMsg API
- **Streamlit Interface**: User-friendly web interface for easy interaction
- **AI-Powered**: Uses Google's Gemini AI model for intelligent conversation and message generation

## 🛠️ Technology Stack

- **Python 3.12+**
- **Streamlit** - Web interface
- **Google Gemini AI** - Language model for intelligent responses
- **Google Sheets API** - Database for rishta profiles
- **Google Custom Search API** - Professional profile verification
- **UltraMsg API** - WhatsApp message delivery
- **OpenAI Agents Framework** - AI agent orchestration

## 📋 Prerequisites

Before running this application, you'll need:

1. **Google Cloud Console Account**
   - Enable Google Sheets API
   - Enable Google Custom Search API
   - Create service account credentials

2. **UltraMsg Account**
   - WhatsApp Business API access
   - Instance ID and Token

3. **Google Sheets Database**
   - Spreadsheet named "RishtaData"
   - Columns: name, age, gender, city, profession

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <https://github.com/tahiralatif/AI-Matchmaker.git>
   cd matchs-finder
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   Or using uv:
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   GOOGLE_CSE_KEY=your_google_custom_search_key
   GOOGLE_CSE_CX=your_custom_search_engine_id
   ULTRAMSG_INSTANCE_ID=your_ultramsg_instance_id
   ULTRAMSG_TOKEN=your_ultramsg_token
   ```

4. **Add Google Service Account Credentials**
   - Download your service account JSON file from Google Cloud Console
   - Rename it to `credentials.json` and place it in the root directory

## 📊 Google Sheets Setup

Create a Google Sheet named "RishtaData" with the following columns:

| name | age | gender | city | profession |
|------|-----|--------|------|------------|
| Ahmad Ali | 28 | male | Lahore | Software Engineer |
| Fatima Khan | 25 | female | Karachi | Doctor |

## 🎯 Usage

1. **Start the application**
   ```bash
   streamlit run main.py
   ```

2. **Access the web interface**
   - Open your browser and go to `http://localhost:8501`

3. **Fill in the form**
   - Select gender preference
   - Enter preferred city
   - Set minimum age
   - Describe the type of rishta you're looking for
   - Provide WhatsApp number (format: +92xxxxxxxxxx)

4. **Let AI Aunty work her magic!**
   - The system will search for matches
   - Verify professional profiles
   - Send a personalized WhatsApp message

## 🤖 How It Works

The AI Rishta Aunty follows a systematic approach:

1. **Match Finding**: Searches the Google Sheets database for candidates matching your criteria
2. **Profile Verification**: Uses Google Custom Search to find LinkedIn/GitHub profiles
3. **Message Crafting**: Creates culturally appropriate, warm messages using AI
4. **Message Delivery**: Sends the message via WhatsApp using UltraMsg API

## 📱 Sample WhatsApp Message

```
Assalamualaikum 🌸

Main hoon aapki purani waqif — Rishte Wali Aunty Rukhsana Begum! 👵✨  

Hamari taraf se aik zabardast rishta ka option hai:

👤 Name: Ahsan Raza  
💼 Profession: Software Engineer  
📍 City: Lahore  
🎂 Age: 27  
🔗 LinkedIn: linkedin.com/in/ahsan-raza

Aap chahein to un se araam se baat shuru kar sakti hain.  
Yeh rishta dekh kar dil bol uthay — "Wah wah, aise ladke tou naseeb walon ko milte hain!" 😍  

📞 Raabta kijiye, such proposals don't wait long
Duaon mein yaad rakhein. 💖  
– AI Rishta Aunty 🤖✨
```

## 🔧 Configuration

The application uses several configuration files:

- `.env` - Environment variables and API keys
- `credentials.json` - Google service account credentials
- `pyproject.toml` - Python project dependencies

## 🚨 Important Notes

- Ensure your WhatsApp number format is correct (+92xxxxxxxxxx)
- The Google Sheet must be accessible by your service account
- UltraMsg requires an active WhsApp Business account
- Respect privacy and consent when sending messages
 Contributie reposieature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source. Please use responsibly and respect privacy laws.

## 🆘 Support

If you encounter any issues:

1. Check your API creden