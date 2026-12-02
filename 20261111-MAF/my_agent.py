import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
import my_agent_def
from agent_framework import InMemoryHistoryProvider
from agent_framework import MCPStdioTool
from clothes_advice_tool import get_clothes_advice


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
from weather_func import get_weather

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

file_share_mcp = MCPStdioTool(
    name="filesystem",
    command="npx",
    args=[
        "-y",
        "@modelcontextprotocol/server-filesystem",
        r"C:\Users\Mandy\Azure\20261028-file_share",
    ],
    description="File system operations",
    load_prompts=False,  # filesystem server 不支援 prompts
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

weather_agent = Agent(
    client=client,
    instructions=my_agent_def.weather_agent_instructions, 
    name=my_agent_def.weather_agent_name,
    tools=[
        get_weather,
    ],
    # context_providers = [InMemoryHistoryProvider("memory", load_messages=True)],
)

weather2mood_mcp = MCPStdioTool(
    name="weather2mood_mcp",
    command="/Users/ryan403/.local/bin/uv",
    args=[
        "--directory",
        "Your Local Stdio MCP Server Folder Path",
        "run",
        "server.py",
    ],
)

fashion_agent = Agent(
    client=client,
    instructions=my_agent_def.fashion_agent_instructions, 
    name=my_agent_def.fashion_agent_name,
    tools=[
        get_clothes_advice,
    ],
    # context_providers = [InMemoryHistoryProvider("memory", load_messages=True)],
)

# Convert agent to tool with custom parameters
fashion_agent_tool = fashion_agent.as_tool(
    name="FashionLookup",
    description="Get clothing advice based on weather conditions",
    arg_name="weather_report",
    arg_description="The weather report to base fashion advice on",
)

# Convert agent to tool with custom parameters
weather_agent_tool = weather_agent.as_tool(
    name="WeatherLookup",
    description="Look up weather information for any location",
    arg_name="query",
    arg_description="The weather query or location",
)

agent = Agent(
    client=client,
    instructions=my_agent_def.instructions, 
    name=my_agent_def.name,
    tools=[
        # web_search_tool,
        # mslearn_mcp,
        # ryan_dice_mcp,
        # file_share_mcp,
        weather_agent_tool,
        fashion_agent_tool,
        # weather2mood_mcp,
    ],
    # context_providers = [InMemoryHistoryProvider("memory", load_messages=True)],
)