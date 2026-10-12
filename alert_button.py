import time
import RPi.GPIO as GPIO
import requests
import os
from dotenv import load_dotenv
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

print("Alert button monitoring system is now active. Press Ctrl+C to stop.")

jsonData = {
	"chat_id": "8636366088",
	"text": "Someone pressed the alert button!"
}

button_pressed = False
try:
	while True:
		if GPIO.input(7) == GPIO.HIGH and not button_pressed:
			requests.post("https://api.telegram.org/bot" + BOT_TOKEN + "/sendMessage", json=jsonData)
			print("Someone pressed the alert button!")
			button_pressed = True

		elif GPIO.input(7) == GPIO.LOW:
			button_pressed = False
		time.sleep(0.1)

except KeyboardInterrupt:
	print("\nMonitoring stopped.")
	GPIO.cleanup()
