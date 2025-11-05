import requests

def fetch_summary_json(channel_id:str , api_key: str,start:str,end:str,timezone:str = "America/Bogota",account_key:str | None = None,timeout: int = 30) -> dict:
    base_url = f"https://webapi.ubibot.com/channels/{channel_id}/summary.json"

    params = {
        "api_key" : api_key,
        "start" : start,
        "end" : end,
        "timezone" : timezone,
    }
    if account_key:
        params["account_key"] = account_key

    r = requests.get(base_url , params = params , timeout = timeout)

    if r.status_code != 200:
        snippet = r.text[:500]
    
        raise RuntimeError( f"HTTP:{r.status_code}:{snippet}")

    data = r.json()

    if "feeds" not in data:
        raise ValueError("The response dont have feeds")
    
    return data