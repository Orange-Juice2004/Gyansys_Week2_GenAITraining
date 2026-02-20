import os
from langchain_openai import AzureChatOpenAI
from openai import AzureOpenAI
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from azure.core.credentials import AzureKeyCredential

load_dotenv()

def createllm(k):
    if k == "AZURE_OPENAI_API_KEY":
        endpoint = os.getenv("endpoint")
        api_version = os.getenv("api_version")
        key = os.getenv("AZURE_OPENAI_API_KEY")
        deployment_name = os.getenv("deployment_name")

        llm = AzureChatOpenAI(
        azure_deployment=deployment_name,
        azure_endpoint=endpoint,
        api_key=key,
        api_version=api_version,
        temperature=0,
        max_retries=5,)

    elif k == "GROQ_API":
        llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.8)

    return llm


def deployEmbedding():
    client = AzureOpenAI(
    api_version="2024-12-01-preview",
    endpoint=os.getenv("endpoint"),
    credential=AzureKeyCredential(os.getenv("AZURE_OPENAI_API_KEY"))
)
    return client

