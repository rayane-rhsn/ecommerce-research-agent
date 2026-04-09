from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from tools.serper_tool import search_items
from models.schemas import NicheResearcherOutPut
from config import GROQ_API,GROQ_MODEL
from utils import groq_retry


class NicheResearcherAgent():
    def __init__(self):
        self.llm=ChatGroq(api_key=GROQ_API,model=GROQ_MODEL)
        self.parser=JsonOutputParser()
        self.prompt=ChatPromptTemplate.from_template("""
                                                        You are a Niche Research Agent.

                                                        Your job is to analyze provided search results and evaluate a niche.

                                                        Your task:

                                                            From the search results, identify:

                                                                - Relevant products in the niche
                                                                - Related sub-niches
                                                                - Overall competition level
                                                                - Overall demand level
                                                                - A concise summary of the niche

                                                        Rules:

                                                            Return no more than 10 products.

                                                            Do not invent information.

                                                            Only use information from the search results.

                                                            Ignore irrelevant or vague content.

                                                            Products must be specific (not generic categories).

                                                            Sub-niches must be distinct and meaningful.

                                                            Demand level must be one of: "high", "medium", "low"

                                                            Competition level must be one of: "high", "medium", "low"

                                                            Base demand level on signals like:
                                                                - popularity mentions
                                                                - trends
                                                                - search interest
                                                                - repeated appearance across sources

                                                            Base competition level on:
                                                                - number of brands mentioned
                                                                - presence of dominant players
                                                                - market saturation indicators

                                                            If information is insufficient, return empty lists or "low".


                                                        Search Results:
                                                        {search_results}

                                                        Return ONLY a valid JSON object in this format:

                                                        {{
                                                        "products": ["...", "..."],
                                                        "sub_niches": ["...", "..."],
                                                        "competition_level": "high | medium | low",
                                                        "demand_level": "high | medium | low",
                                                        "summary": "..."
                                                        }}""")

    def run(self,niche:str)->NicheResearcherOutPut:
        print("[NicheResearcherAgent]: looking for informations about the niche....")
        results=[]
        query_1=f"{niche} market size competitors price range"
        results_1=search_items(query_1)
        f_1="\n\n".join([f"title : {f['title']}\nsnippet : {f['snippet']}" for f in results_1])
        results.append(f_1)

        query_2=f"{niche} trends 2026 new releases demand growth"
        results_2=search_items(query_2)
        f_2="\n\n".join([f"title : {f['title']}\nsnippet : {f['snippet']}" for f in results_2])
        results.append(f_2)
        
        query_3=f"{niche}"
        results_3=search_items(query_3)
        f_3="\n\n".join([f"title : {f['title']}\nsnippet : {f['snippet']}" for f in results_3])
        results.append(f_3)

        results_str="\n\n".join(f for f in results)
        print("[NicheResearcherAgent]: evaluating the niche....")
        chain=self.prompt|self.llm|self.parser
        invoke_with_retry=groq_retry(chain.invoke)
        json_formmatted_response=invoke_with_retry({"search_results" : results_str })

        infos=NicheResearcherOutPut(**json_formmatted_response)
        return infos
