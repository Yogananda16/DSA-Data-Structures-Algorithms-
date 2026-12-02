
import requests

def get_contributions(employee_id, headers):
    response = requests.get(
        f"{PAYROLL_API}/employees/{employee_id}",
        headers=headers,
        timeout=10
    )

    response.raise_for_status()
    return response.json()
