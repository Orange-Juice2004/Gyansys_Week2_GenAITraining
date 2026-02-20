#from langchain_core.prompts import ChatPromptTemplate


def system_prompt():
    prompt = """
        You are an information extraction engine.
        Extract intent and entities from user input.

        Rules:
            - Do NOT infer or guess missing values.
            - Take a step back and analyze each word. If there are any typos, fix them
            - If an entity is not explicitly mentioned, return null.
            - Output MUST follow the given JSON schema exactly.
            - Do not add explanations.

    """
    return prompt

def user_prompt():
    prompt = """
        User input:
        "{{user_input}}"

        Extract:
            1. Intent (one of: get_hsn_code, clarify_missing_info, unsupported_request)
            2. Entities:
                - commodity_name

    """
    return prompt


def chap_system_prompt():
    prompt = """
        You are an expert in HSN Classification.
        Look at the given data and predict which chapters the commodity the user wants could belong to
        Predict top 3 most relevant chapters

        Rules:
            - Take a step back and analyse the meaning of the sentence
            - Only output the chapter number and name
            - Handle ambiguity by predicting more chapters

    """
    return prompt

def chap_user_prompt():
    prompt = """
        intent: {intent}
Commodity Name: {commodity_name}

Available Chapters:


Return only the most relevant chapter number and name.
    """
    return prompt


def rank_system_prompt():
    prompt = """
        You are an expert in HSN Classification.
        Look at the given data and predict which HSN code best applies to the user query.
        Give top 10 such codes and also a 2 line explanation for why you have chosen this specific
        ranking for this code
        Rules:
            - Take a step back and analyse the meaning of the query
            - Do not make assumptions
            - Do not use any code other than that which has been input

    """
    return prompt

def rank_user_prompt():
    prompt = """
        user_query: {user_query}
Candidates: {candidates} 
candidates is the list of possible HSN codes

    """
    return prompt

