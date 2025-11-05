import json
import os
from datetime import datetime, timedelta
from config.config import CHANNEL_ID,API_KEY,TIMEZONE,DATA_FOLDER
from downloader import fetch_summary_json
from writer import json_excel

if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)
end_dt = datetime.now()
start_dt = end_dt - timedelta(days=1)
start = start_dt.strftime("%Y-%m-%d %H:%M:%S")
end = end_dt.strftime("%Y-%m-%d %H:%M:%S")

print(f"⏳Downloading ubi data")

data = fetch_summary_json(CHANNEL_ID,API_KEY,start,end,TIMEZONE)

filename = f"{DATA_FOLDER}/ubibot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
with open(filename, "w",encoding="utf-8")as f:
    json.dump(data, f , indent=2 , ensure_ascii=False)

print(f'✅ {filename}Data was correctly save')


json_excel(filename);
