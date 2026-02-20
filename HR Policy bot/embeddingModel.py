import os
from langchain_openai import AzureOpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

def createembed():
    embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=os.getenv("endpoint"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("embedding_api_version"),  
    azure_deployment=os.getenv("deployment")
)
    return embeddings

