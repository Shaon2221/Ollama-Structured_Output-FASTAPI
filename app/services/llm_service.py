import os
import logging
from langchain.chat_models import init_chat_model
from app.models.schemas import TechnicalTutorial, Product

logger = logging.getLogger("uvicorn.error")

class LLMService:
    def __init__(self):
        model_name = os.getenv("OLLAMA_MODEL", "gemma3:latest")
        logger.info(f"Initializing LLM with model: {model_name}")
        self.llm = init_chat_model(
            model=model_name,
            model_provider="ollama",
            temperature=0
        )
        self.tutorial_llm = self.llm.with_structured_output(TechnicalTutorial, method="json_schema")
        self.product_llm = self.llm.with_structured_output(Product, method="json_schema")

    def generate_tutorial(self, topic: str) -> TechnicalTutorial:
        """
        Generates a technical tutorial based on the provided topic.
        """
        try:
            logger.info(f"Generating tutorial for topic: {topic}")
            response = self.tutorial_llm.invoke(f"Write a tutorial on: {topic}")
            return response
        except Exception as e:
            logger.error(f"Error generating tutorial: {e}")
            raise e

    def extract_product_info(self, text: str) -> Product:
        """
        Extracts product information from the provided text.
        """
        try:
            logger.info(f"Extracting product info from text: {text[:50]}...")
            
            # Use a more descriptive prompt to guide the model
            prompt = (
                "You are an expert extraction algorithm. You will receive unstructured text, often from website scrapes, which contains a lot of noise (menus, footers, reviews, etc.).\n"
                "Your goal is to extract the details of the MAIN product described.\n\n"
                "Extract the following fields:\n"
                "- Product Name: The main name of the product. Look for repeated headers or 'Item details'.\n"
                "- Product URL: The URL where the product can be bought (or null if not found).\n"
                "- Trade Price: The discounted, current, or trade price (e.g. 'Now Price', 'Sale Price').\n"
                "- Actual Price: The original price before discount (e.g. 'Original Price').\n"
                "- Supplier: The name of the vendor, shop, or manufacturer (e.g. 'Owned by', 'Designed by').\n"
                "- Dimension: Physical dimensions. Combine Width, Height, Depth if listed separately.\n\n"
                "Rules:\n"
                "1. Ignore reviews, unrelated links, and navigation text.\n"
                "2. If a field is definitely not present, return null.\n"
                "3. Return the output in strict JSON format matching the schema.\n\n"
                f"Text:\n{text}"
            )
            
            response = self.product_llm.invoke(prompt)
            return response
        except Exception as e:
            logger.error(f"Error extracting product info: {e}")
            raise e

llm_service = LLMService()
