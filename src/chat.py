import os
from dotenv import load_dotenv
from search import search_prompt
from langchain_openai import ChatOpenAI

load_dotenv()

def valid_env():
    for k in ("OPENAI_MODEL"):
        if not os.getenv(k):
            raise Exception(f"Missing environment variable: {k}")

def main():
    question = input("Faça sua pergunta: ")
    
    prompt_runnable = search_prompt()
    model = ChatOpenAI(model=os.getenv("OPENAI_MODEL"), temperature=0.5)
    
    chain = prompt_runnable | model
    result = chain.invoke(question)
    
    print(result.content)

if __name__ == "__main__":
    main()