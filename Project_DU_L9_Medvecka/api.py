import requests


import requests

class API:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_example_bugs(self):
        try:
            response = requests.get(f"{self.BASE_URL}/todos")
            response.raise_for_status()
            data = response.json()

            return data[:5]

        except requests.exceptions.RequestException as e:
            print("Error fetching data:", e)
            return []

    def get_posts(self):
        try:
            response = requests.get(f"{self.BASE_URL}/posts")
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print("Error:", e)
            return []

    def create_post(self, title, body):
        payload = {
            "title": title,
            "body": body,
            "userId": 1
        }

        try:
            response = requests.post(f"{self.BASE_URL}/posts", json=payload)
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print("Error:", e)
            return None
