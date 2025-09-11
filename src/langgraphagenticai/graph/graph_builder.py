from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.tools.search_tool import get_tools, create_tool_node
from langgraph.prebuilt import ToolNode, tools_condition
from src.langgraphagenticai.nodes.chatbot_with_tool_node import ChatbotWithToolNode

class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):
        """
        Build a basic chatbot graph using LangGraph.
        This method initialized a chatbot node using the 'BasicChatbotNode' class
        and integrates it into the graph structure. The chatbot node is set as both the
        entry and exit point of the  graph, allowing for a simple conversational flow.
        """

        self.basic_chatbot_node = BasicChatbotNode(self.llm)

        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def chatbot_with_tools_build_graph(self, tavily_api_key=None):
        """
        Build an advanced chatbot graph with tool integration.
        This method creates a chatbot graph that includes both chatbot node
        and tool node. It defines tools, initializes the chatbot with tool
        capabilities, and sets up conditional and diredct edges between nodes.
        The chatbot node is ser as the entry point.
        """
        
        ## Define the tool and tool node
        tools = get_tools(tavily_api_key)
        tool_node = create_tool_node(tools)

        ## Define LLM
        llm  = self.llm

        ## Define the chatbot node
        obj_chatbot_with_node = ChatbotWithToolNode(llm)
        chatbot_node = obj_chatbot_with_node.create_chatbot(tools)

        ## Add nodes
        self.graph_builder.add_node("chatbot", chatbot_node)
        self.graph_builder.add_node("tools", tool_node)

        ## Define edges
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_conditional_edges("chatbot", tools_condition, {"tools": "tools", END: END})
        self.graph_builder.add_edge("tools", "chatbot")

    def setup_graph(self, usecase: str, tavily_api_key = None):
        """
        Set up the graph for the selected use case.
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        elif usecase == "Chatbot with Web":
            self.chatbot_with_tools_build_graph(tavily_api_key)
        else:
            raise ValueError(f"Failed to load: {usecase}")
        
        return self.graph_builder.compile()