import json
import os
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions
from langchain_openai import AzureOpenAIEmbeddings
from chromadb.config import Settings
from langchain_core.documents import Document
from embeddingmodel import createembed
from flatten import flatten_chapters
from dotenv import load_dotenv
load_dotenv()

embedding_model = createembed()
all_json_files = []
json_files = list(Path("data/chapters").glob("*.json"))[:96]
for file in json_files:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
            all_json_files.append(data)
    
DATA_FOLDER = "data/embeddings"

records = []
for chapter in all_json_files:
    records.extend(flatten_chapters(chapter))

print(f"Total subheadings extracted: {len(records)}")

client = chromadb.Client(
     Settings(
          persist_directory = "./chroma_db",
          is_persistent = True
     )
)

# embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
#     model_name="all-MiniLM-L6-v2"
# )

class AzureEmbeddingFunction:
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model

    def __call__(self, input):
        return self.embedding_model.embed_documents(input)
    
    def name(self):
        return "azure-openai-embedding"
    
azure_embedding_function = AzureEmbeddingFunction(embedding_model)

try:
    collection = client.get_collection(
        name="hsn_subheadings",
        embedding_function=azure_embedding_function
    )
    print("Collection already exists. Skipping embedding.")
    exit()
except:
    collection = client.create_collection(
        name="hsn_subheadings",
        embedding_function=azure_embedding_function
    )

documents = []
metadatas = []
ids = []
results=[]

for i, record in enumerate(records):
    text = f"""
    Chapter {record['chapter']}
    HSN {record['hsn_code']}
    {record['description']}
    """

    documents.append(text.strip())
    metadatas.append({
        "chapter": record["chapter"],
        "hsn_code": record["hsn_code"],
        "level": record["level"],
        "code_length": len(record["hsn_code"])
})
    ids.append(f"hsn_{i}")

BATCH_SIZE = 1000  # safe size under limit

for i in range(0, len(documents), BATCH_SIZE):
    collection.add(
        documents=documents[i:i+BATCH_SIZE],
        metadatas=metadatas[i:i+BATCH_SIZE],
        ids=ids[i:i+BATCH_SIZE]
    )


print("Embedding complete and stored in ChromaDB :)")