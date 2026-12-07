import requests

token = "8307935868:AAGHVRmw017Q45YV85JfHxA0AMPMFmsDL-Q"
chat_id = "7111385241"
mensaje = "Proba_mesua."

url = f"https://api.telegram.org/bot{token}/sendMessage"
data = {"chat_id": chat_id, "text": mensaje}

response = requests.post(url, data=data)
print(response.json())