import os
import streamlit as st
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input = user_controls_input
    
    def get_llm_model(self):
        try:
            groq_api_key = self.user_controls_input["GROQ_API_KEY"]
            selected_groq_model = self.user_controls_input.get("selected_groq_model")
            if not groq_api_key and not os.environ.get("GROQ_API_KEY", ""):
                st.error("Please Enter the Groq API Key")
                return None  # Stop if no API key is provided

            # Use the provided API key, or fallback to environment variable
            api_key_to_use = groq_api_key if groq_api_key else os.environ.get("GROQ_API_KEY", "")
            llm = ChatGroq(model=selected_groq_model, api_key=api_key_to_use)
            
        except Exception as e:
            raise ValueError(f"Error occurred with Exception: {e}")
        return llm