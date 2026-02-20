from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI
from llm import createllm
from schemas import intentPlan
from prompt import xtract_system_prompt
from prompt import xtract_user_prompt
from prompt import answer_system_prompt
from prompt import answer_user_prompt
from schemas import answerPlan
from retrieval import retrieval

user_input = input("Enter what you're looking for \n")

extractor_llm = createllm("AZURE_OPENAI_API_KEY").with_structured_output(intentPlan)

prompt = ChatPromptTemplate.from_messages([
    ("system",xtract_system_prompt()),
    ("user",xtract_user_prompt())
])

extractor_chain = prompt | extractor_llm

extraction = extractor_chain.invoke(user_input)
print(extraction)
print("\n\n")
query = extraction.intent
policies = retrieval(query)

answer_llm = createllm("AZURE_OPENAI_API_KEY").with_structured_output(answerPlan)

prompt = ChatPromptTemplate.from_messages([
    ("system",answer_system_prompt()),
    ("user",answer_user_prompt())
])

answer_chain = prompt | answer_llm

result = answer_chain.invoke({
    "intent" : extraction.intent,
    "policies" : policies
})
print(result)



