# VeriFact - Next Steps Checklist (Twilio Edition)

## ✅ Completed
- [x] Created complete FastAPI backend with WhatsApp webhook handlers
- [x] Implemented Gemini AI integration for text and image fact-checking
- [x] Migrated from Meta WhatsApp API to Twilio WhatsApp API
- [x] Set up project structure with all configuration files
- [x] Created comprehensive documentation (README.md)
- [x] Tested server locally - runs successfully on port 8000

## 🔜 What You Need to Do

### 1. Get API Credentials (30 minutes)

#### Google Gemini API Key
1. Visit https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key

#### Twilio WhatsApp API
1. Sign up at https://www.twilio.com/try-twilio
2. Verify your phone number
3. Get your **Account SID** and **Auth Token** from the dashboard
4. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
5. Activate your sandbox by sending the join code to the Twilio number
6. Copy your **Twilio WhatsApp Sandbox Number** (format: `whatsapp:+14155238886`)

### 2. Update Configuration (5 minutes)
1. Open `c:\Anti-g\Vital-step\.env`
2. Replace placeholder values with your actual credentials:
   ```
   GEMINI_API_KEY=<your_actual_gemini_key>
   TWILIO_ACCOUNT_SID=<your_twilio_account_sid>
   TWILIO_AUTH_TOKEN=<your_twilio_auth_token>
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ```

### 3. Push to GitHub (10 minutes)
```bash
cd c:\Anti-g\Vital-step
git init
git add .
git commit -m "Initial commit: VeriFact bot with Twilio"
# Create a new repo on GitHub.com, then:
git remote add origin https://github.com/YOUR_USERNAME/verifact-bot.git
git push -u origin main
```

### 4. Deploy to Render (15 minutes)
1. Log in to https://render.com/
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port 10000`
   - **Instance Type**: Free
5. Add environment variables (same as .env file)
6. Click "Create Web Service"
7. Wait 2-3 minutes for deployment
8. **Copy your Render URL** (e.g., https://verifact-bot.onrender.com)

### 5. Configure Twilio Webhook (10 minutes)
1. Go back to Twilio Console
2. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Scroll to **Sandbox Configuration**
4. Set **When a message comes in**: `https://YOUR_RENDER_URL.onrender.com/webhook`
5. Method: **POST**
6. Click **Save**

### 6. Test Your Bot! (5 minutes)
1. Open WhatsApp
2. Send your join code to the Twilio sandbox number (if not already joined)
3. Send a test message:
   ```
   NASA found dinosaurs on Mars
   ```
4. You should get a fact-checked response within 5 seconds!

### 7. Optional: Keep-Alive Setup (10 minutes)
1. Sign up at https://uptimerobot.com/
2. Add new monitor:
   - **URL**: `https://your-render-url.onrender.com/`
   - **Interval**: 5 minutes
3. This prevents Render from sleeping

### 8. Production (Future)
For production beyond testing:
1. Purchase a dedicated Twilio WhatsApp number
2. Apply for WhatsApp Business API approval
3. Remove sandbox restrictions

## 📚 Reference Documents
- **Setup Guide**: `README.md`
- **Configuration Template**: `.env.example`

## ⏱️ Total Time Estimate
Approximately **1.5 hours** to complete all steps.

## 🆘 If You Get Stuck
- Check README.md for detailed troubleshooting
- Render logs: Dashboard → Your Service → Logs tab
- Twilio logs: Console → Monitor → Logs

## 🎯 Key Differences from Meta API
- **No webhook verification endpoint** - Twilio doesn't require GET /webhook
- **Form data instead of JSON** - Twilio sends form-encoded data
- **Simpler setup** - No Business Manager, no System Users
- **Trial limitations** - Sandbox number only, limited credits

---

**Current Status**: Local development complete ✅ | Ready for deployment 🚀
