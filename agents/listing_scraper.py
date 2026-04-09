from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from tools.serper_tool import search_listings
from models.schemas import NicheResearcherOutPut,ListingScraperOutPut,ListingItem
from config import GROQ_API,GROQ_MODEL
from utils import groq_retry

class ListingScraperAgent():
    def __init__(self):
     self.llm=ChatGroq(api_key=GROQ_API,model=GROQ_MODEL)
     self.parser=JsonOutputParser()
     self.prompt=ChatPromptTemplate.from_template("""You are a Listing Scraper Agent.

                                                Your job is to transform product names into real market listings using provided search results.

                                                Your task:

                                                    For each product name, analyze the search results and extract real product listings.

                                                    For each listing, identify:

                                                        - Product title
                                                        - Price (number only, no currency symbols if possible)
                                                        - Currency (if available)
                                                        - Platform (e.g., Amazon, AliExpress, eBay, etc.)
                                                        - URL

                                                Rules:

                                                    Do not invent listings.

                                                    Only use information from the search results.

                                                    Only extract real, purchasable product listings (ignore blogs, guides, or articles).

                                                    If price is a range, take the most relevant visible price.

                                                    If currency is missing, infer it if obvious from context, otherwise return null.

                                                    If any field is missing, return null for that field.

                                                    Avoid duplicates (same product, same platform, same price).

                                                    Keep listings relevant to the exact product name.

                                                    Limit to the most relevant 3–5 listings per product.

                                                Product Names:
                                                {products}

                                                Search Results:
                                                {search_results}

                                                Return ONLY a valid JSON array in this format:

                                                [
                                                {{
                                                    "product_name": "...",
                                                    "listings": [
                                                    {{
                                                        "title": "...",
                                                        "price": 0,
                                                        "currency": "...",
                                                        "platform": "...",
                                                        "rating": "...",
                                                        "rating_count":"..."
                                                    }}
                                                    ]
                                                }}
                                                ]""")

    def scrape(self,niche_output:NicheResearcherOutPut)->dict:
        print("[scraper]: scraping the products")
        products_results={}
        for i,p in enumerate(niche_output.products):
            print(f"product {i+1}/{len(niche_output.products)}")
            result=search_listings(p)[:10]
            results=[]
            for k,r in enumerate(result):  
                print(f"--result {k+1}/{len(result)}")
                print()
                title=r["title"]
                price=r["price"]
                source=r["source"]
                rating=r.get("rating",None)
                rating_count=r.get("ratingCount",None)
                product_result={"price": price,
                                "title": title,
                                "source": source,
                                "rating": rating,
                                "rating_count": rating_count}
                results.append(product_result)
            products_results[p]=results
        return products_results


    def run(self,niche_output:NicheResearcherOutPut)->list[ListingScraperOutPut]:
        print("[ListingScraperAgent]: listing the products...")
        products_results=self.scrape(niche_output)
        chain=self.prompt|self.llm|self.parser
        invoke_with_retry=groq_retry(chain.invoke)
        json_formmatted_response=invoke_with_retry({"products" : niche_output.products,
                                                    "search_results" : products_results })
        listingscraperoutput=[ListingScraperOutPut(**product_dict) for product_dict in json_formmatted_response]
        return listingscraperoutput
        

        