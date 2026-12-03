import requests

BASE_URL = "http://127.0.0.1:5005"

print("===== TEST 1: Matching search =====")

data = {
    "entries": [
        {
            "title": "Surfing in Santa Teresa",
            "content": "The waves were clean and the water was warm."
        },
        {
            "title": "Learning Microservices",
            "content": "Today I worked on my CS 361 project."
        },
        {
            "title": "Surf Session",
            "content": "Went surfing in Ocean Beach."
        }
    ],
    "search_term": "surf"
}

response = requests.post(BASE_URL + "/search", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())


print("\n===== TEST 2: Case-insensitive search =====")

data = {
    "entries": [
        {
            "title": "Learning Python",
            "content": "Practiced Flask today."
        }
    ],
    "search_term": "PYTHON"
}

response = requests.post(BASE_URL + "/search", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())


print("\n===== TEST 3: No matches =====")

data = {
    "entries": [
        {
            "title": "Thanksgiving",
            "content": "Made dinner with family."
        }
    ],
    "search_term": "surf"
}

response = requests.post(BASE_URL + "/search", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())


print("\n===== TEST 4: Empty entries =====")

data = {
    "entries": [],
    "search_term": "surf"
}

response = requests.post(BASE_URL + "/search", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())