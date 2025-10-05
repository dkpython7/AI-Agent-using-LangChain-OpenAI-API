import os
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent, AgentType, load_tools

llm = ChatOpenAI(temperature=0, model_name="gpt-4o")  

tools = load_tools(["serpapi", "llm-math"], llm=llm)   

agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

print(agent.run("Find the latest research news about 'agentic AI' and summarize in 3 bullets."))
