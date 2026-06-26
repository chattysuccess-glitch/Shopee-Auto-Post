import requests


def download_image(url):

    filename = "images/temp.jpg"

    response = requests.get(url)

    with open(filename, "wb") as file:
        file.write(response.content)

    return filename