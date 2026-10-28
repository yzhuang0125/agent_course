import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
import my_agent_def
from agent_framework import InMemoryHistoryProvider

# Microsoft Foundry - Azure OpenAI
#from agent_framework.openai import OpenAIChatClient
#agent = OpenAIChatClient(
#    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
#    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#    model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"),
#).as_agent(
#  instructions=my_agent_def.instructions, 
#   name=my_agent_def.name,
#    context_providers = [InMemoryHistoryProvider("memory", load_messages=True)],
#)

# Microsoft Foundry - Azure OpenAI
from agent_framework.openai import OpenAIChatClient
from agent_framework import Agent
from agent_framework import MCPStreamableHTTPTool


#mslearn_mcp = MCPStreamableHTTPTool(
 #   name="Microsoft Learn MCP",
  #  url="https://learn.microsoft.com/api/mcp",
#)

#mslearn_mcp = MCPStreamableHTTPTool(
 #   name="Yahoo Finance MCP",
  #  url="https://gateway.mcpservers.org/yahoo-finance/mcp",
#)

ryan_dice_mcp = MCPStreamableHTTPTool(
    name="Ryan Dice Server",
    url="http://127.0.0.1:8000/mcp",
)

client = OpenAIChatClient(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"),
)

web_search_tool = client.get_web_search_tool(
    user_location={"city": "Taipei", "country": "TW"},
#    user_location={"city": "Taoyuan", "country": "TW"},
    search_context_size="low",
)

agent = Agent(
    client=client,
    instructions=my_agent_def.instructions, 
    name=my_agent_def.name,
    tools=[
        # web_search_tool,
        # mslearn_mcp,
        ryan_dice_mcp,
    ],
    # context_providers = [InMemoryHistoryProvider("memory", load_messages=True)],
)