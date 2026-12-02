
import time
import requests

def fetch_ticket(url, headers):
    for attempt in range(3):
        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            # Stop if the request is invalid or forbidden
            if response.status_code in (401, 403, 404):
                response.raise_for_status()

            # Retry temporary problems
            if response.status_code in (429, 502, 503):
                response.raise_for_status()

            response.raise_for_status()
            return response.json()

        except (
            requests.Timeout,
            requests.ConnectionError,
            requests.HTTPError
        ) as error:

            if isinstance(error, requests.HTTPError):
                status = error.response.status_code
                if status not in (429, 502, 503):
                    raise

            if attempt == 2:
                raise

            time.sleep(2 ** attempt)
