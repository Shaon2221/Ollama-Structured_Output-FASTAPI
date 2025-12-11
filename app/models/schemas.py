from typing import List, Optional
from pydantic import BaseModel, Field

class Step(BaseModel):
    explanation: str = Field(description="Reasoning for this specific step")
    output: str = Field(description="The code or result for this step")

class TechnicalTutorial(BaseModel):
    """Schema for a technical tutorial generator."""
    title: str = Field(description="A catchy title for the tutorial")
    difficulty: str = Field(description="Beginner, Intermediate, or Advanced")
    prerequisites: List[str] = Field(description="List of required software or knowledge")
    steps: List[Step] = Field(description="Ordered list of tutorial steps")
    final_summary: str = Field(description="Brief conclusion")

class TutorialRequest(BaseModel):
    topic: str

class Product(BaseModel):
    product_name: Optional[str] = Field(None, description="Name of the product")
    product_url: Optional[str] = Field(None, description="URL of the product")
    trade_price: Optional[str] = Field(None, description="Trade price of the product")
    actual_price: Optional[str] = Field(None, description="Actual price of the product")
    supplier: Optional[str] = Field(None, description="Supplier of the product")
    dimension: Optional[str] = Field(None, description="Dimensions of the product")

class ProductExtractionRequest(BaseModel):
    text: str
