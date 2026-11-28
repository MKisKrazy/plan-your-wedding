from langchain.tools import tool
from dotenv import load_dotenv
from tavily import TavilyClient
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
    
)

load_dotenv()

tavily_client= TavilyClient()

@tool
def web_search(query:str)-> str:
    """search the web for the given query and return the results"""
    logging.info(f"Searching the web for the topic:{query}")
    return tavily_client.search(query)
