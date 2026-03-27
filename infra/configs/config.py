import os
from dotenv import load_dotenv

load_dotenv()

database_url = os.getenv('DATABASE_URL')
api_key = os.getenv('API_KEY')

print(database_url)