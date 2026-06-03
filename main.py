from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama as Ollama

load_dotenv()

def main():
    print("Hello from langchain-git!")
    information = """why pepole like langchain?"""
    prompt = PromptTemplate(input_variables=["information"], template=information)
    # llm = ChatOpenAI(model="gpt-3.5-turbo")
    llm = Ollama(model="gemma3:270m")
    chain =prompt | llm
    result = chain.invoke(input={"information": information})
    print(result)


if __name__ == "__main__":
    main()
