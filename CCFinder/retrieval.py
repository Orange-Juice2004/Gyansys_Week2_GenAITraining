from vectordb import get_collection

def hsn_code_retrieval(user_query: str, predicted_chapter: str):

    collection = get_collection()  
    results = collection.query(    
        query_texts=[user_query],
        n_results=3,
        where={
            "$and": [
                {"chapter": predicted_chapter},
                {"level": 2}
            ]
        }
    )

    return results
