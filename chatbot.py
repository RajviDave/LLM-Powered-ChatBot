import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

google_api_key = os.getenv("google_studio_key")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.5,
    google_api_key=google_api_key
)

#this is one way but in langchain there is dedictaed templete called promtTemplate
# response = llm.invoke(
#     "I want to open a restaurant for Italian food. Suggest me 5 names"
# )

from langchain_core.prompts import PromptTemplate

prompt_template_name=PromptTemplate(
    input_variables=['Cuisine'],
    template="I want to open new restaurant for {Cuisine}. Suggest me names"
)

# prompt_template_name.format(Cuisine="Italian")

#Here we have input template in LLM
from langchain_classic.chains import LLMChain

name_chain = prompt_template_name | llm
response = name_chain.invoke({"Cuisine": "Mexican"})
# print(response)

prompt_template_items=PromptTemplate(
    input_variables=['Restaurant_Name'],
    template="Suggest Some items for {Restaurant_Name}. Return it as comma space"
)

food_item_chain=LLMChain(llm=llm, prompt=prompt_template_items)

from langchain_classic.chains import SimpleSequentialChain
#Here we will create Sequential chain where input of one component is output of previous one 

chain=SimpleSequentialChain(chains = [name_chain,food_item_chain])
response=chain.invoke({"Cuisine":"Indian"})
print(response)