import os
from decouple import config

CHANNEL_ID = config("CHANNEL_ID")

API_KEY = config("WRITE_KEY")

TIMEZONE = config("TIMEZONE", default="America/Bogota")

DATA_FOLDER = config("FOLDER", default = "data")

os.makedirs(DATA_FOLDER, exist_ok = True)