from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI
from llm import createllm
from schemas import intentPlan 
from schemas import chapterPlan 
from prompt import system_prompt
from prompt import user_prompt
#from datafetching import retrieval
import pandas as pd 
from prompt import chap_system_prompt
from prompt import chap_user_prompt 
from chapterDictionary import returnDictionary
from retrieval import hsn_code_retrieval
from schemas import outputPlan
from prompt import rank_system_prompt
from prompt import rank_user_prompt

df = pd.read_csv(
    "data\HS_Code_Automation_Results_20251010_173344(Sheet1).csv",
    encoding="latin1"
    )
#User input(we are expecting the commodity from the user)
user_input = input("Enter what you're looking for \n")

parser = PydanticOutputParser(pydantic_object=intentPlan)

s_prom = system_prompt()
u_prom = user_prompt()

prompt = ChatPromptTemplate.from_messages([
    ("system", s_prom),
    ("user",u_prom)
])

#llm initialization
llm = createllm("AZURE_OPENAI_API_KEY").with_structured_output(intentPlan)

#entity and intent extraction
result = llm.invoke(user_input)

if not result.entities.commodity_name:
    result.intent = "clarify_missing_info"

print(result)

chapter_prompt = ChatPromptTemplate.from_messages([
    ("system", chap_system_prompt()),
    ("user",chap_user_prompt())
])

llm2 = createllm("AZURE_OPENAI_API_KEY").with_structured_output(chapterPlan)

input_dict = result.model_dump()
chapter_dict = returnDictionary()
chapter_chain = chapter_prompt | llm2
commodity_input = {
    #"chapters_dict": chapter_dict,
    "intent": result.intent,
    "commodity_name": result.entities.commodity_name
}
chapter = chapter_chain.invoke(commodity_input)
print(chapter)

codes = []

for inde, chapters in enumerate(chapter.index):
    hsn_code = hsn_code_retrieval(user_input,chapters)
    print(hsn_code)
    codes.append(hsn_code)

hsn_c = codes#.model_dump()

llm3 = createllm("AZURE_OPENAI_API_KEY").with_structured_output(outputPlan)

ranker_prompt = ChatPromptTemplate.from_messages([
    ("system", rank_system_prompt()),
    ("user",rank_user_prompt())
])



ranker_chain = ranker_prompt | llm3
ranker_input = {
    "user_query" : user_input,
    "candidates" : hsn_c#.model_dump()
}
ranking = ranker_chain.invoke(ranker_input)
print(ranking)

print("\n\n\n")
print("RANKED OUTPUTS:\n")

for index, code in enumerate(ranking.hsn):
    print("Rank:\t{index}\n")
    print("HSN Code:\t"+code+"\n")
    print("Description:\t"+ranking.description[index]+"\n")
    print("Explanation:\t"+ranking.explanation[index]+"\n")


