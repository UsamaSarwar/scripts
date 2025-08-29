import requests
import random
import time

BASE_URL = "https://komarev.com/ghpvc/?username=UsamaSarwar&label=Profile+views&color=9F7AEA&style=flat"
NUM_PINGS = 100

print(f"Starting to ping {BASE_URL} {NUM_PINGS} times...")

for i in range(1, NUM_PINGS + 1):
    rand = random.randint(1, 1_000_000)
    url = f"{BASE_URL}&rand={rand}"
    response = requests.get(url)
    print(f"Ping {i} of {NUM_PINGS} completed. Status: {response.status_code}")
    # Optional: time.sleep(0.1)

print("----------------------------------------")
print(f"Script finished! {NUM_PINGS} pings sent to the URL.")
print("Your profile view counter should now be incremented.")
print("----------------------------------------")