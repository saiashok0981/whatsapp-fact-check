# Local Testing Guide for VeriFact with Twilio

## Step 1: Install ngrok

ngrok creates a secure tunnel to your localhost, giving you a public URL that Twilio can use.

### Download ngrok:
1. Visit https://ngrok.com/download
2. Download for Windows
3. Extract the zip file
4. (Optional) Move ngrok.exe to a folder in your PATH

OR install via Chocolatey:
```bash
choco install ngrok
```

## Step 2: Start ngrok Tunnel

Open a NEW terminal (keep your server running) and run:

```bash
ngrok http 8000
```

You'll see output like:
```
Session Status                online
Forwarding                    https://abc123.ngrok.io -> http://localhost:8000
```

**Copy the HTTPS URL** (e.g., https://abc123.ngrok.io)

## Step 3: Configure Twilio Webhook

1. Go to https://console.twilio.com/
2. Navigate to **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Scroll to **Sandbox Configuration**
4. Set:
   - **When a message comes in**: `https://abc123.ngrok.io/webhook`
   - **Method**: POST
5. Click **Save**

## Step 4: Join Twilio Sandbox (if not done)

1. Find your sandbox number in Twilio Console
2. Open WhatsApp
3. Send the join code (e.g., "join <code>") to the Twilio number
4. Wait for confirmation

## Step 5: Test Your Bot!

Send these test messages to your Twilio WhatsApp number:

### Test 1: Greeting
```
Hello
```
Expected: Bot introduces itself and explains what it does

### Test 2: Fact Check - Text
```
NASA just announced they found dinosaurs on Mars
```
Expected: ❌ FALSE verdict with explanation and source

### Test 3: Fact Check - Image
Send a screenshot of a fake news headline

Expected: Bot analyzes the image and provides verdict

## Monitoring

### Watch Server Logs
In your original terminal (where uvicorn is running), you'll see:
- Incoming webhook requests
- Message processing
- Gemini API responses

### Watch ngrok Dashboard
Visit http://127.0.0.1:4040 in your browser to see:
- All incoming webhook requests
- Request/response details
- Useful for debugging

## Troubleshooting

### No webhook received
- Ensure ngrok is running
- Check Twilio webhook URL matches ngrok URL
- Verify Twilio sandbox is active

### Bot doesn't respond
- Check server logs for errors
- Verify credentials in .env are correct
- Check Gemini API quota (15 RPM limit)

### Image download fails
- Verify TWILIO_AUTH_TOKEN is correct
- Check server logs for specific error

## When You're Done Testing

1. Press Ctrl+C in ngrok terminal to stop tunnel
2. Press Ctrl+C in server terminal to stop server
3. Deploy to Render for permanent hosting

---

**Note**: ngrok free tier URL changes every time you restart. For permanent testing, deploy to Render.
