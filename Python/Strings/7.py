import os
import requests

# read the credentials securely
token = os.environ["ZENDESK_ACCESS_TOKEN"]

# Zendesk API endpoint
url = "https://company.zendesk.com/api/v2/tickets/123.json"

# include access token
headers = {
    "Authorization": f"Bearer {token}" 
}

# Request the ticket
response = requests.get(
    url,
    headers=headers,
    timeout=10
)

# check for errors
response.raise_for_status()

# read the result
ticket = response.json()

print(ticket)


