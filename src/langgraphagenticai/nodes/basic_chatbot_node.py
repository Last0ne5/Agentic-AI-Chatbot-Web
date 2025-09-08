from src.langgraphagenticai.state.state import State

class BasicChatbotNode:
    """
    Basic Chatbot logic implementation.
    """
    def __init__(self, model):
        self.llm=model

    def process(self,state:State) -> State:
        """
        Process the input state and generate a response using the LLM.
        """
        return {"messages":self.llm.invoke(state["messages"])}