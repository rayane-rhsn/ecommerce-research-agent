from agents.gap_analyser import GapAnalyzerAgent
from agents.listing_scraper import ListingScraperAgent
from agents.niche_researcher import NicheResearcherAgent
from agents.report_generator import ReportGeneratorAgent
from models.schemas import NicheResearcherOutPut,ListingItem,ListingScraperOutPut,PricingAnalystOutput,GapAnalyzerOutPut,ReportGeneratorOutPut
from tools.pricing_analyst import price_analyst
from tools.serper_tool import search_items, search_listings
from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Optional


class AgentState(TypedDict):
    niche:str
    niches : Optional[NicheResearcherOutPut]
    listing_scraper : list[ListingScraperOutPut]
    price_analysis : list[PricingAnalystOutput]
    gap_analysis : list[GapAnalyzerOutPut]
    report : Optional[ReportGeneratorOutPut]


def niche_researcher_node(state:AgentState):
        niche_researcher=NicheResearcherAgent()
        niches=niche_researcher.run(state["niche"])
        return {"niches" : niches}

def listing_scraper_node(state:AgentState):
    scraper=ListingScraperAgent()
    listings=scraper.run(state["niches"])
    return  {"listing_scraper" : listings}

def price_analyst_node(state:AgentState):
    analysis=price_analyst(state["listing_scraper"])
    return {"price_analysis" : analysis}

def gap_analyser_node(state:AgentState):
    gap_analyser=GapAnalyzerAgent()
    gaps=gap_analyser.run(state["niches"],state["price_analysis"],state["listing_scraper"])
    return {"gap_analysis" : gaps}

def reporter_node(state:AgentState):
    reporter=ReportGeneratorAgent()
    report=reporter.run(state["niches"],state["price_analysis"],state["gap_analysis"])
    return {"report" : report}

graph=StateGraph(AgentState)
graph.add_node("niche_researcher" , niche_researcher_node)
graph.add_node("listing_scraper" , listing_scraper_node)
graph.add_node("price_analyst" , price_analyst_node)
graph.add_node("gap_analyser" , gap_analyser_node)
graph.add_node("reporter" , reporter_node)


graph.add_edge(START,"niche_researcher")
graph.add_edge("niche_researcher","listing_scraper")
graph.add_edge("listing_scraper","price_analyst")
graph.add_edge("price_analyst","gap_analyser")
graph.add_edge("gap_analyser","reporter")
graph.add_edge("reporter",END)

start=graph.compile()
if __name__ == "__main__":

    print("reached loop")
    while True:
        begin=input("Helloo, this is the E-commerce product research agent, type 'start' to begin the project:\n-")
        niche=input("what niche do you want us to work on ? :\n-")
        if begin=="start":
            start.invoke({"niche":niche,
                            "niches" : None,
                            "listing_scraper" : [],
                            "price_analysis" : [],
                            "gap_analysis" : [],
                            "report" : None})
        else :
            print("type 'start'!!!!")
    print("script ended")