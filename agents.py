from langchain.tools import tool
from langchain.messages import HumanMessage
from tools import web_search
from langchain.agents import create_agent
import logging
from models import openai_model

#configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

#creating subagents

logging.info("Initialising SubAgent 1 ...")
subagent1= create_agent(model=openai_model,tools=[web_search],name='SubAgent1')

logging.info("Initialising SubAgent 2 ...")
subagent2= create_agent(model=openai_model,tools=[web_search], name="SubAgent2")

@tool
def delegating_to_subagent1(query:str)->str:
    """Search the web for the given topic by delegating the task to SubAgent1 to do so"""
    logging.info(f"Searching the web for {query} using Subagent 1...")
    response = subagent1.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content

@tool
def delegating_to_subagent2(query:str)->str:
    """Search the web for the given topic by delegating the task to SubAgent2 to do so"""
    logging.info(f"Searching the web for {query} using Subagent 2...")
    response = subagent2.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content




