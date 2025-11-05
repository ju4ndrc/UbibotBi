import os
import json
from openpyxl import Workbook, load_workbook
from config.config import CHANNEL_ID,DATA_FOLDER

EXCEL_FILE = os.path.join(DATA_FOLDER, f"{CHANNEL_ID}_data.xlsx")

def build_field_map(channel: dict)-> dict:
    return {f"field{i}":channel.get(f"field{i}") for i in range(1,16) if channel.get(f"field{i}")}

def flatten_feed(feed: dict, field_map: dict) -> dict:
    flat = {}
    for key, value in feed.items():
        if isinstance(value,dict):
            pretty_key = field_map.get(key, key)
            for subk, subv in value.items():
                flat[f"{pretty_key}_{subk}"] = subv
        else:
            if key in field_map:
                flat[field_map[key]] = value
            else:
                flat[key] = value
    return flat

def json_excel(json_file:str):
    with open(json_file,"r",encoding="utf-8")as f:
        data = json.load(f)
    feeds = data.get("feeds",[])
    channel = data.get("channel",{})

    if not feeds:
        print("⚠️json dont have any feeds")
        return
    
    field_map = build_field_map(channel)

    sample_flat = flatten_feed(feeds[0],field_map)

    if not os.path.exists(EXCEL_FILE):
        wb = Workbook()
        ws = wb.active
        ws.title = f"{CHANNEL_ID}_UbiBI"

        headers = list(sample_flat.keys())
        ws.append(headers)
        wb.save(EXCEL_FILE)
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active

    headers = [cell.value for cell in ws[1]]
    new_cols = [k for k in sample_flat.keys() if k not in headers]

    if new_cols:
        for col in new_cols:
            headers.append(col)
            ws.cell(row=1,column=len(headers),value=col)

    try:
        ts_col_idx = headers.index("created_at") + 1
    except ValueError:
        ts_col_idx = None

    existing_timestamps = set()
    if ts_col_idx:
        for row in ws.iter_rows(min_row = 2, min_col = ts_col_idx, max_col=ts_col_idx,values_only=True):
            existing_timestamps.add(row[0])

    rows_added = 0
    for feed in feeds:
        flat = flatten_feed(feed, field_map)
        ts = flat.get("created_at")
        if ts_col_idx and ts in existing_timestamps:
            continue
        row = [flat.get(h, None) for h in headers]
        ws.append(row)
        rows_added = rows_added + 1
    wb.save(EXCEL_FILE)
    print(f"📋 {rows_added}rows added to {EXCEL_FILE}")


