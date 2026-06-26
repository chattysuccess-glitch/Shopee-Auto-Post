import requests
from config import PAGE_ID, PAGE_ACCESS_TOKEN


def post_to_facebook(message):
    url = f"https://graph.facebook.com/v25.0/{PAGE_ID}/feed"

    data = {
        "message": message,
        "access_token": PAGE_ACCESS_TOKEN
    }

    response = requests.post(url, data=data)

    print(f"Status : {response.status_code}")
    print(response.json())


def post_photo(photo_path, caption):
    url = f"https://graph.facebook.com/v25.0/{PAGE_ID}/photos"

    with open(photo_path, "rb") as photo:
        files = {
            "source": photo
        }

        data = {
            "caption": caption,
            "access_token": PAGE_ACCESS_TOKEN
        }

        response = requests.post(
            url,
            files=files,
            data=data
        )

    print(f"Status : {response.status_code}")
    print(response.json())