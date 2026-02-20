from langchain_community.vectorstores import Chroma
from embeddingModel import createembed
embeddings = createembed()
vectorstore = Chroma(
        persist_directory="./hr_policy_db",
        embedding_function=embeddings
    )
def retrieval(query):
    retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 5}
)

    results = retriever.invoke(query)
    return results
