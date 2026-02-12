# VeriFact - AI-Powered WhatsApp Fact-Checker (Twilio Edition)

![Version](https://img.shields.io/badge/version-1.0-blue)
![Status](https://img.shields.io/badge/status-MVP-green)

VeriFact is a WhatsApp bot that instantly verifies news claims using Google Gemini 1.5 Flash with real-time Google Search grounding. Users can forward text messages or images (screenshots) to check their authenticity.

## 🎯 Key Features

- **Text Support**: Verify forwarded news claims and text messages
- **Image Support**: Extract and verify claims from screenshots and images (OCR + Multimodal)
- **Real-Time Verification**: Uses Google Search grounding for current information
- **Zero-Cost Architecture**: Runs on free tiers (Gemini, Twilio Trial, Render)
- **Instant Response**: Background processing ensures <5 second response time

## 🏗️ Architecture

```
User (WhatsApp) → Twilio WhatsApp API → Render (FastAPI) → Google Gemini 1.5 Flash
                                                                    ↓
                                                           Google Search Tool
```

## 📋 Prerequisites

Before you begin, you'll need:

1. **Google Gemini API Key**
   - Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Create a new API key
   - Free tier: 15 requests per minute

2. **Twilio Account**
   - Sign up at [Twilio.com](https://www.twilio.com/try-twilio)
   - Get a trial account (free credits included)
   - Enable WhatsApp Sandbox for testing
   - Get your Account SID and Auth Token

3. **Render Account** (for deployment)
   - Sign up at [Render.com](https://render.com/)
   - Free tier available

4. **GitHub Account**
   - Render deploys from GitHub repositories

## 🚀 Quick Start

### 1. Local Development Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd Vital-step

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file from template
copy .env.example .env
# Then edit .env with your actual credentials
```

### 2. Configure Environment Variables

Edit `.env` with your credentials:

```env
GEMINI_API_KEY=your_actual_gemini_key
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### 3. Set Up Twilio WhatsApp Sandbox

1. Go to [Twilio Console](https://console.twilio.com/)
2. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Follow the instructions to activate your sandbox (send a code to the Twilio number)
4. Copy your sandbox number (format: `whatsapp:+14155238886`)

### 4. Run Locally (Testing)

```bash
uvicorn main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` to see the API documentation.

## 🌐 Deployment to Render

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: VeriFact WhatsApp bot"
git remote add origin <your-github-repo-url>
git push -u origin main
```

### Step 2: Deploy on Render

1. Log in to [Render.com](https://render.com/)
2. Click **"New"** → **"Web Service"**
3. Connect your GitHub account and select your repository
4. Configure the service:
   - **Name**: `verifact-bot` (or your choice)
   - **Region**: Choose nearest to you
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port 10000`
   - **Instance Type**: Free

5. **Add Environment Variables**:
   - `GEMINI_API_KEY`
   - `TWILIO_ACCOUNT_SID`
   - `TWILIO_AUTH_TOKEN`
   - `TWILIO_WHATSAPP_NUMBER`

6. Click **"Create Web Service"**
7. Wait 2-3 minutes for deployment
8. Copy your Render URL (e.g., `https://verifact-bot.onrender.com`)

### Step 3: Configure Twilio Webhook

1. Go to [Twilio Console](https://console.twilio.com/)
2. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Scroll down to **Sandbox Configuration**
4. Set **When a message comes in**: `https://verifact-bot.onrender.com/webhook`
5. Method: **POST**
6. Click **Save**

## 🔧 Preventing Cold Starts (Keep-Alive)

Render's free tier sleeps after 15 minutes of inactivity. To keep it running:

1. Sign up at [UptimeRobot](https://uptimerobot.com/) or [Cron-job.org](https://cron-job.org/)
2. Create a monitor that pings `https://verifact-bot.onrender.com/` every 10 minutes
3. This keeps the server warm for instant responses

## 📱 Usage

1. Open WhatsApp
2. Send a message to the Twilio sandbox number with your join code (e.g., "join <code>")
3. Once connected, send a text claim:
   ```
   NASA just announced they found dinosaurs on Mars
   ```
4. Or send a screenshot of a news article
5. Receive verdict within 5 seconds:
   ```
   ❌ FALSE
   
   Summary: There is no evidence or announcement from NASA 
   regarding dinosaurs on Mars. This claim appears to be 
   fabrication or satire.
   
   Source: https://www.nasa.gov/mars-exploration
   ```

## 🧪 Testing

```bash
# Check if server is running
curl https://verifact-bot.onrender.com/

# Should return: {"status":"VeriFact bot is running","provider":"Twilio"}
```

## 📊 Limitations (Free Tier)

- **Gemini API**: 15 requests per minute
- **Twilio Trial**: Limited to sandbox number + trial credits
- **Render**: Cold start after 15 min inactivity (~30s wake time)

## 🔐 Production Setup

For production use beyond testing:

1. **Upgrade Twilio**: Purchase a dedicated WhatsApp number
2. **Request WhatsApp Business Approval**: Required for production
3. **Monitor Usage**: Track API calls and costs

## 🛠️ Troubleshooting

### Webhook Not Receiving Messages
- Ensure Twilio webhook is set to your Render URL + `/webhook`
- Check Render logs for incoming requests
- Verify Render service is "Live" (not sleeping)

### No Response from Bot
- Check Render is "Live" (not sleeping)
- Check Render logs for errors
- Verify Twilio credentials are correct

### "Failed to download image"
- Ensure `TWILIO_AUTH_TOKEN` is correct
- Check image URL is accessible

## 📚 Tech Stack

- **Backend**: FastAPI (Python)
- **AI Model**: Google Gemini 1.5 Flash
- **Grounding**: Google Search Retrieval
- **Messaging**: Twilio WhatsApp API
- **Hosting**: Render
- **Image Processing**: Pillow (PIL)

## 🤝 Contributing

This is an MVP project. Future enhancements:
- Multilingual support
- Voice note transcription and verification
- Image hash caching (reduce API costs)
- Rate limiting and queuing

## 📄 License

MIT License - feel free to use and modify!

## 🙋 Support

For issues or questions, please open an issue on GitHub.

---

**Built with ❤️ using zero-cost infrastructure**
