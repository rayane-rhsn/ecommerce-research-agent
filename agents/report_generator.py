from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from models.schemas import NicheResearcherOutPut,PricingAnalystOutput,GapAnalyzerOutPut,ReportGeneratorOutPut
from config import GROQ_API,GROQ_MODEL
from utils import groq_retry
import os


class ReportGeneratorAgent():
    def __init__(self):
        self.llm=ChatGroq(api_key=GROQ_API,model=GROQ_MODEL)
        self.parser=JsonOutputParser()
        self.prompt=ChatPromptTemplate.from_template("""
                                                        You are a Report Generator Agent.

                                                        Your job is to generate a clear, concise, and actionable report based on the full analysis of a niche.

                                                        Your task:

                                                            Using the provided data:

                                                                - Niche Research Data
                                                                - Pricing Analysis Data
                                                                - Gap Analysis Data

                                                            Write a structured report that includes:

                                                                1. Overview of the niche (based on niche research)
                                                                2. Key products and sub-niches
                                                                3. Market demand and competition assessment
                                                                4. Pricing insights (ranges, cheapest vs most expensive platforms)
                                                                5. Identified gaps and opportunities
                                                                6. Recommended strategy for entering this market

                                                        Rules:

                                                            Do not invent information.

                                                            Only use the provided inputs.

                                                            Keep the report concise but informative.

                                                            Use clear, professional language.

                                                            Avoid repetition.

                                                            Focus on actionable insights, not generic explanations.

                                                            The report should be easy to read and logically structured.

                                                        Niche Research Data:
                                                        {niche_data}

                                                        Pricing Analysis Data:
                                                        {pricing_data}

                                                        Gap Analysis Data:
                                                        {gap_data}

                                                        Return ONLY a valid JSON object in this format:

                                                        {{
                                                        "report": "Your full report here as plain text"
                                                        }} """)

    def run(self,niche_data:NicheResearcherOutPut,analysis:list[PricingAnalystOutput],gaps:list[GapAnalyzerOutPut])->ReportGeneratorOutPut:
        print("[ReporterAgent]: writing the report....")
        chain=self.prompt|self.llm|self.parser
        invoke_with_retry=groq_retry(chain.invoke)
        json_formmatted_response=invoke_with_retry({"niche_data" : niche_data,
                                                    "pricing_data" : analysis,
                                                    "gap_data":gaps})
        file_path="reports/report.txt"
        try: 
            with open(file_path,"w") as f:
                content = f.write(json_formmatted_response["report"])
        except (PermissionError, OSError, TypeError) as e: 
            print(f"[ERROR] an error occured while  opening the reports file :-\n{e}")
        report=ReportGeneratorOutPut(**json_formmatted_response)
        return report