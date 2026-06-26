import os
from dotenv import load_dotenv

load_dotenv()

# Facebook
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
PAGE_ID = os.getenv("PAGE_ID")

# Path
DATA_FOLDER = "data"
IMAGE_FOLDER = "images"
LOG_FOLDER = "logs"

PRODUCT_FILE = os.path.join(DATA_FOLDER, "products.csv")
DATABASE = os.path.join(DATA_FOLDER, "posted.db")