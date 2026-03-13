from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent

from tools.order_lookup import order_lookup
from tools.refund_policy import refund_policy
from tools.product_info import product_info
from tools.faq_tools import faq_search
import os
from dotenv import load_dotenv

load_dotenv()
os.getenv("OPENAI_API_KEY")


llm = ChatOpenAI(model="gpt-4o-mini")


tools = [
    order_lookup,
    refund_policy,
    product_info,
    faq_search
]


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful customer support AI agent."),
        ("human", "{input}"),
        ("ai", "{agent_scratchpad}")
    ]
)


agent = create_openai_tools_agent(llm, tools, prompt)

agent_executor = AgentExecutor(agent=agent, tools=tools)