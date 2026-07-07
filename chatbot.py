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
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()

prompt_template_name = PromptTemplate(
    input_variables=["Cuisine"],
    template="""
Suggest exactly ONE restaurant name for {Cuisine}.
Return only the restaurant name.
"""
)

prompt_template_items = PromptTemplate(
    input_variables=["Restaurant_Name"],
    template="""
Suggest 10 menu items for {Restaurant_Name}.
Return them as comma-separated values.
"""
)

name_chain = (
    prompt_template_name
    | llm
    | parser
)

food_chain = (
    prompt_template_items
    | llm
    | parser
)

def generate_restaurant(cuisine):
    restaurant = name_chain.invoke({"Cuisine": cuisine})

    menu = food_chain.invoke({
        "Restaurant_Name": restaurant
    })

    return {
        "restaurant_name": restaurant,
        "menu_items": menu.split(",")
    }

if __name__=="__main__":
    print(generate_restaurant("Indian"))