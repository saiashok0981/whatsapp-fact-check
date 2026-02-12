import os
import requests
import uvicorn
from fastapi import FastAPI, Request, HTTPException, BackgroundTasks, Form
from twilio.rest import Client
from twilio.request_validator import RequestValidator
import google.generativeai as genai
from PIL import Image
import io
from urllib.parse import unquote

# --- CONFIGURATION (Load from Environment Variables) ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")  # e.g., "whatsapp:+14155238886"

# --- SETUP GEMINI ---
genai.configure(api_key=GEMINI_API_KEY)
# Using 1.5 Flash because it's fast and free-tier eligible
model = genai.GenerativeModel('gemini-1.5-flash')

# --- SETUP TWILIO ---
twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

app = FastAPI()

# --- HELPER: SEND WHATSAPP MESSAGE VIA TWILIO ---
def send_whatsapp_message(to_number, message_text):
    """
    Send a WhatsApp message using Twilio API
    to_number should be in format: whatsapp:+1234567890
    """
    try:
        message = twilio_client.messages.create(
            body=message_text,
            from_=TWILIO_WHATSAPP_NUMBER,
            to=to_number
        )
        print(f"Message sent: {message.sid}")
    except Exception as e:
        print(f"Failed to send message: {e}")

# --- HELPER: DOWNLOAD IMAGE FROM TWILIO ---
def get_image_bytes(media_url):
    """
    Download media from Twilio's media URL
    Twilio requires HTTP Basic Auth using Account SID and Auth Token
    """
    try:
        response = requests.get(
            media_url,
            auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        )
        if response.status_code == 200:
            return response.content
        return None
    except Exception as e:
        print(f"Failed to download image: {e}")
        return None

# --- CORE LOGIC: FACT CHECKER ---
def process_message(sender_number, message_body, num_media, media_url=None):
    """
    Process incoming WhatsApp message from Twilio
    This runs in the background so we can return '200 OK' instantly.
    """
    try:
        response_text = ""
        
        # PROMPT DESIGN
        base_prompt = """
        You are a Fact-Check Bot. 
        1. Analyze the input.
        2. If it's a news claim, check its veracity.
        3. If it's a casual greeting (hi, hello), just say hello back and explain what you do.
        4. Output format: 
           - Verdict: [TRUE / FALSE / MISLEADING / UNVERIFIABLE]
           - Explanation: (Short summary)
           - Source: (If you found one)
        """

        # Check if message has media (image)
        if num_media > 0 and media_url:
            # Download and process image
            img_bytes = get_image_bytes(media_url)
            
            if img_bytes:
                # Convert to PIL Image for Gemini
                img = Image.open(io.BytesIO(img_bytes))
                
                # Ask Gemini with Image + Search
                response = model.generate_content(
                    contents=[base_prompt + "\nAnalyze this image.", img],
                    tools='google_search_retrieval'
                )
                response_text = response.text
            else:
                response_text = "Failed to download image from WhatsApp."
        
        elif message_body:
            # Process text message
            response = model.generate_content(
                contents=f"{base_prompt}\nUser Text: {message_body}",
                tools='google_search_retrieval' 
            )
            response_text = response.text
        else:
            response_text = "I only understand text and images for now!"

        # Send result back to user
        send_whatsapp_message(sender_number, response_text)

    except Exception as e:
        print(f"Error processing message: {e}")
        send_whatsapp_message(sender_number, "I encountered an error while checking that.")

# --- TWILIO WEBHOOK RECEIVER ---
@app.post("/webhook")
async def receive_whatsapp(
    background_tasks: BackgroundTasks,
    From: str = Form(...),
    Body: str = Form(default=""),
    NumMedia: int = Form(default=0),
    MediaUrl0: str = Form(default=None),
    MediaContentType0: str = Form(default=None)
):
    """
    Receive WhatsApp messages from Twilio
    Twilio sends data as form-encoded fields, not JSON
    """
    try:
        # Log incoming message
        print(f"Message from {From}: {Body}")
        print(f"Media count: {NumMedia}")
        
        # Offload processing to background to respond quickly
        background_tasks.add_task(
            process_message,
            From,  # sender number in format: whatsapp:+1234567890
            Body,  # message text
            NumMedia,  # number of media items
            MediaUrl0  # URL of first media item (if any)
        )
        
    except Exception as e:
        print(f"Error receiving message: {e}")
    
    # Twilio expects a 200 OK response (TwiML response is optional)
    return {"status": "ok"}

# --- HEALTH CHECK ENDPOINT ---
@app.get("/")
async def health_check():
    return {"status": "VeriFact bot is running", "provider": "Twilio"}
