import pywhatkit
import datetime

print("\nTYPE DETAILS BELOW 👇")

number = input("Enter WhatsApp number with country code (+923001234567): ").strip()
message = input("Enter message: ").strip()

now = datetime.datetime.now()
hour = now.hour
minute = now.minute + 1  # 1 minute later

print("\nPlease DO NOT touch mouse or keyboard...")
print("WhatsApp message will be sent in 1 minute")

pywhatkit.sendwhatmsg(
    phone_no=number,
    message=message,
    time_hour=hour,
    time_min=minute,
    wait_time=20,
    tab_close=True,
    close_time=3
)

print("✅ Message scheduled successfully")


