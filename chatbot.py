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

response = llm.invoke(
    "I want to open a restaurant for Italian food. Suggest me 5 names"
)

print(response.content)