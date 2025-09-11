from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import ToolNode
import os

def get_tools(tavily_api_key=None):
    """
    Return the lists of tools to be used in the chatbot.
    """
    if tavily_api_key:
        os.environ["TAVILY_API_KEY"] = tavily_api_key
    tools = [TavilySearchResults(max_results=2)]
    return tools

def create_tool_node(tools):
    """
    Create and returns a tool node for graph.
    """
    return ToolNode(tools=tools)