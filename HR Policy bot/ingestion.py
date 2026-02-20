import os
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from embeddingModel import createembed
from langchain_community.vectorstores import Chroma
from langchain_openai import AzureOpenAIEmbeddings



PDF_FOLDER = "data/policies"
documents = []

for file in os.listdir(PDF_FOLDER):
    if file.endswith(".pdf"):
        file_path = os.path.join(PDF_FOLDER, file)
        reader = PdfReader(file_path)

        full_text = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

        documents.append(
            Document(
                page_content=full_text,
                metadata={
                    "source": file,
                    "policy_name": file.replace(".pdf", "")
                }
            )
        )

print(f"Loaded {len(documents)} policy documents.")

def clean_text(text):
    lines = text.split("\n")
    cleaned = []

    for line in lines:
        if len(line.strip()) > 3:  
            cleaned.append(line.strip())

    return "\n".join(cleaned)

for doc in documents:
    doc.page_content = clean_text(doc.page_content)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=160,
    separators=["\n\n", "\n", ".", " "]
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

embeddings = createembed()

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./hr_policy_db"   
)

print("Vector DB successfully created :D")

# retriever = vectorstore.as_retriever(
#     search_type="mmr",
#     search_kwargs={"k": 5}
# )

# results = retriever.invoke("Can I carry forward sick leave?")

# for r in results:
#     print("\n---")
#     print(r.metadata["policy_name"])
#     print(r.page_content[:500])
