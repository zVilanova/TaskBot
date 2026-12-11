import requests

API_URL = "http://localhost:5160/api/Tasks"

PRIORITY_MAP = {
    "Low": 0,
    "Medium": 1,
    "High": 2,
}


def get_tasks():
    response = requests.get(
        API_URL,
        timeout=10,
    )

    response.raise_for_status()

    return response.json()


def create_task(title, priority, description=None):

    response = requests.post(
        API_URL,
        json={
            "title": title,
            "description": description,
            "priority": PRIORITY_MAP[priority],
        },
        timeout=10,
    )

    response.raise_for_status()

    return response.json()
