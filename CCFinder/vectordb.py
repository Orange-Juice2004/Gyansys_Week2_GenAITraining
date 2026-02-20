import chromadb
from chromadb.config import Settings
from embeddingmodel import createembed

embedding_model = createembed()

class AzureEmbeddingFunction:
    def __init__(self, embedding_model):   
        self.embedding_model = embedding_model

    def embed_documents(self, input):
        return self.embedding_model.embed_documents(input)

    def embed_query(self, input):
        if isinstance(input, list):
            input = input[0]
        embedding = self.embedding_model.embed_query(input)
        return [embedding]

    def __call__(self, input):
        return self.embed_documents(input)

    def name(self):
        return "azure-openai-embedding"



def get_collection():
    client = chromadb.Client(
        Settings(
            persist_directory="./chroma_db",
            is_persistent=True
        )
    )

    azure_embedding_function = AzureEmbeddingFunction(embedding_model)

    collection = client.get_collection(
        name="hsn_subheadings",
        embedding_function=azure_embedding_function
    )

    return collection
