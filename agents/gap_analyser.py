from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from models.schemas import NicheResearcherOutPut,PricingAnalystOutput,GapAnalyzerOutPut,ListingScraperOutPut
from config import GROQ_API,GROQ_MODEL
from utils import groq_retry


class GapAnalyzerAgent():
    def __init__(self):
        self.llm=ChatGroq(api_key=GROQ_API,model=GROQ_MODEL)
        self.parser=JsonOutputParser()
        self.prompt=ChatPromptTemplate.from_template("""
                                                      You are a Gap Analysis Agent.


                                                        Your job is to analyze niche data and pricing data to identify profitable opportunities and market gaps.

                                                        Your task:

                                                            Using the provided niche research and pricing analysis:

                                                            Identify:

                                                                - Pricing gaps (large differences between cheapest and most expensive listings)
                                                                - Underserved segments (sub-niches with demand but lower competition)
                                                                - Opportunities for differentiation (based on pricing, positioning, or product angle)
                                                                - Potential entry strategies for a seller

                                                        Rules:

                                                            Do not invent data.

                                                            Only use the provided inputs.

                                                            Focus on actionable insights, not general observations.

                                                            A gap must be concrete and exploitable (pricing inefficiency, positioning gap, or unmet need).

                                                            Avoid generic advice.

                                                            If no clear opportunity exists, return an empty list for opportunities.

                                                            Keep explanations concise and specific.

                                                        Niche Research Data:
                                                        {niche_data}

                                                        Pricing Analysis Data:
                                                        {pricing_data}

                                                        listing data:
                                                        {listings}

                                                        Return ONLY a valid JSON object in this format:

                                                        
                                                        {{
                                                            "product": "...",
                                                            "type_": "pricing_gap | underserved_segment | differentiation",
                                                            "description": "...",
                                                            "evidence": "...",
                                                            "recommended_strategy": "..."
                                                            }} """)

    def run(self,niche_data:NicheResearcherOutPut,analysis:list[PricingAnalystOutput],listings:list[ListingScraperOutPut])->list[GapAnalyzerOutPut]:
        chain=self.prompt|self.llm|self.parser
        gaps=[]
        invoke_with_retry=groq_retry(chain.invoke)
        for i,p in enumerate(analysis):
            print(f"[GapAnalyzerAgent]: analysing product {i+1}/{len(analysis)}")
            json_formmatted_response=invoke_with_retry({"niche_data" : niche_data,
                                                        "pricing_data" : p,
                                                        "listings": listings })
            if isinstance(json_formmatted_response, list):
               gap=[GapAnalyzerOutPut(**dict_) for dict_ in  json_formmatted_response]
               gaps.extend(gap)
            else :
              gap=GapAnalyzerOutPut(**json_formmatted_response)
              gaps.append(gap)
        return gaps
       