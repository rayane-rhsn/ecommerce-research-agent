import requests
from config import SERPER_API,research_config
from utils import requests_session


def search_items(niche:str)-> list[dict]:
  query=f"Find 5–10 trending and high-demand products in the {niche} niche."
  max_items=research_config["max_items"]
  url="https://google.serper.dev/search"
  headers = {"X-API-KEY": SERPER_API,
             "Content-Type": "application/json"}
  payload = {"q": query,
             "num": research_config["max_items"]}
  try:  
   session=requests_session()
   response= session.post(url, headers=headers, json=payload)
   response.raise_for_status()
   response_json=response.json()
   response_content=response_json["organic"]
   return  response_content
  except Exception as e :
     print(f"[ERROR: searching for items]:\n-{e}")
     return []

def search_listings(product:str)->list[dict]:
    query=product
    url="https://google.serper.dev/shopping"
    headers = {"X-API-KEY": SERPER_API,
               "Content-Type": "application/json"}
    payload = {"q": query,
               "num":  research_config["max_items"]}
    try:  
        session=requests_session()
        response= session.post(url, headers=headers, json=payload)
        response.raise_for_status()
        response_json=response.json()
        response_content=response_json["shopping"]
        return  response_content
    except Exception as e :
        print(f"[ERROR: searching for items]:\n-{e}")
        return {}