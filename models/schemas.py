from pydantic import BaseModel
from typing import List, Optional

class NicheResearcherOutPut(BaseModel):
    products : list[str]
    sub_niches : list[str]
    competition_level : str
    demand_level : str
    summary : str

class ListingItem(BaseModel):
    title: str
    price: Optional[float] = None
    currency: Optional[str] = None
    platform: Optional[str] = None
    rating: Optional[float] = None
    rating_count: Optional[int] = None

class ListingScraperOutPut(BaseModel):
    product_name : str
    listings : list[ListingItem]

class PricingAnalystOutput(BaseModel):
    product_name : str
    min_price : Optional[float] = None
    max_price : Optional[float] = None
    average_price : Optional[float] = None
    common_price_range : Optional[str] = None
    cheapest_platform : Optional[str] = None
    most_expensive_platform : Optional[str] = None

class GapAnalyzerOutPut(BaseModel):
    product: str
    type_: str
    description: str
    evidence: str
    recommended_strategy: str

class ReportGeneratorOutPut(BaseModel):
    report : str