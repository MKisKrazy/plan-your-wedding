from langchain.agents import create_agent
from langchain.messages import HumanMessage
from agents import delegating_to_subagent1,delegating_to_subagent2
from prompts import USER_PROMPT_FOR_MAIN_AGENT,WEDDING_PLANNER_AGENT_PROMPT
from models import openai_model
import logging

#configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# asking user for the rquirements
logging.info("Asking user for their requirements")
user_requirements=input("Please state your requirements for your wedding\n")

#updating the system prompt
updated_system_prompt = WEDDING_PLANNER_AGENT_PROMPT.format(requirements=user_requirements)

# creating the main agent
logging.info("initialising main wedding planner agent ...")
main_wedding_planner_agent = create_agent(model=openai_model,
                                          system_prompt=updated_system_prompt,
                                          tools=[delegating_to_subagent2,delegating_to_subagent1],
                                          name="MainWeddingPlannerAgent")

# invoking the main agent
logging.info("invoking the wedding planner agent ...")
main_response = main_wedding_planner_agent.invoke({"messages":[HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]})

# printing the response
print("\n Wedding Planner's Response:")
print(main_response["messages"][-1].content)



