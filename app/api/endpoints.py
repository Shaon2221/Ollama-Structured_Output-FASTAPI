from fastapi import APIRouter, HTTPException
import logging
from app.models.schemas import TechnicalTutorial, TutorialRequest, Product, ProductExtractionRequest
from app.services.llm_service import llm_service

router = APIRouter()
logger = logging.getLogger("uvicorn.error")

@router.post("/tutorial", response_model=TechnicalTutorial)
async def create_tutorial(request: TutorialRequest):
    try:
        logger.info(f"Received tutorial request: {request.topic}")
        tutorial = llm_service.generate_tutorial(request.topic)
        return tutorial
    except Exception as e:
        logger.error(f"Error processing tutorial request: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/product", response_model=Product)
async def extract_product(request: ProductExtractionRequest):
    try:
        logger.info("Received product extraction request")
        product = llm_service.extract_product_info(request.text)
        return product
    except Exception as e:
        logger.error(f"Error processing product extraction: {e}")
        raise HTTPException(status_code=500, detail=str(e))
