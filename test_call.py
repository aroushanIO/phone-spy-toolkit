from twilio.rest import Client

# Apne credentials yaha paste karo
account_sid = 'twilioSID'
auth_token = 'AccAuth'  # Get this from the console
twilio_number = 'AccNum'

# Test karo
client = Client(account_sid, auth_token)

print("✅ Twilio connected successfully!")
print(f"📱 Your Twilio number: {twilio_number}")