import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_KEY = os.getenv("COINBASE_API_KEY")
API_SECRET = os.getenv("COINBASE_API_SECRET")
API_PASSPHRASE = os.getenv("COINBASE_API_PASSPHRASE")

if not all([API_KEY, API_SECRET, API_PASSPHRASE]):
    raise Exception("Please set your Coinbase API key, secret, and passphrase in the .env file")
