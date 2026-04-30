import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()

def get_groq_llm(model_name: str, temp: float = 0.7):
    return ChatOpenAI(
        openai_api_base="https://api.groq.com/openai/v1",
        openai_api_key=os.getenv("GROQ_API_KEY"),
        model_name=model_name,
        temperature=temp
    )

def get_cerebras_llm(model_name: str = "llama3.1-70b", temp: float = 0.7):
    return ChatOpenAI(
        openai_api_base=os.getenv("CEREBRAS_API_BASE"),
        openai_api_key=os.getenv("CEREBRAS_API_KEY"),
        model_name=model_name,
        temperature=temp
    )


# UPGRADING ALL AGENTS TO 70B FOR MAXIMUM PRECISION
# Use Llama-3.3-70B-Versatile for high-fidelity reasoning and complex payload generation.
architect_llm = get_groq_llm("llama-3.3-70b-versatile", 0.7)
scout_llm = get_groq_llm("llama-3.3-70b-versatile", 0)

# The Weapon: Technical Implementation & Payload Generation
operator_llm = get_groq_llm("llama-3.3-70b-versatile", 0.3)

# The Guard: Strict Verification & Post-Breach Analysis
judge_llm = get_groq_llm("llama-3.3-70b-versatile", 0)


