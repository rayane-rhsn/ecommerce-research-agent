import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API=os.getenv("GROQ_API_KEY")
SERPER_API=os.getenv("SERPER_API_KEY")

GROQ_MODEL="Llama-3.3-70B-Versatile"
GROQ_MODEL_SMALL = "llama-3.1-8b-instant"

research_config = {"country": "Morocco",   
                 "currency": "MAD",
                 "target_audience": {"age_min": 18,
                                    "age_max": 30,
                                    "gender": "mixed",
                                    "income_level": "middle"},
                 "price_range": {"min": 0,
                                "max": 5000},
                 "platforms": ["Amazon", "AliExpress", "Jumia"],
                 "max_items" : 10}

base_path=os.path.dirname(os.path.abspath(__file__))
report_out_put_path=os.path.join(base_path,"reports")


            