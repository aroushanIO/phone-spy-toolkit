from twilio.rest import Client
import time

# Your Twilio credentials
account_sid = 'twilioSID'
auth_token = 'AccAuth'  # Get this from the console
twilio_number = 'AccNum'

client = Client(account_sid, auth_token)

def test_call(phone_number):
    """
    Make a test call to check if number picks up
    """
    print(f"Calling {phone_number}...")
    
    try:
        # Make the call
        call = client.calls.create(
            to=phone_number,  # Number to test
            from_=twilio_number,
            url='http://demo.twilio.com/docs/voice.xml',  # Demo message
            timeout=30  # Hang up if no answer after 30 seconds
        )
        
        print(f"Call initiated! Call SID: {call.sid}")
        print(f"Initial status: {call.status}")
        
        # Monitor the call status
        for i in range(20):  # Check for up to 40 seconds
            time.sleep(2)
            call = client.calls(call.sid).fetch()
            print(f"Status: {call.status} | Duration: {call.duration}s")
            
            # Stop checking if call reached a final state
            if call.status in ['completed', 'busy', 'failed', 'no-answer', 'canceled']:
                break
        
        # Return final result
        return {
            'phone_number': phone_number,
            'status': call.status,
            'duration': call.duration,
            'answered': call.status == 'completed',
            'busy': call.status == 'busy'
        }
        
    except Exception as e:
        print(f"Error: {e}")
        return None

# Test it - BUT FIRST: You need to verify the number you want to call!
# On trial accounts, you can only call verified numbers

# Ye lines file ke end mein add karo
test_number = input("Phone number enter karo (with country code, e.g., +919876543210): ")
result = test_call(test_number)

if result:
    print("\n" + "="*50)
    print("FINAL RESULT:")
    print(f"Number: {result['phone_number']}")
    print(f"Status: {result['status']}")
    print(f"Answered: {result['answered']}")
    print(f"Busy: {result['busy']}")
    print("="*50)