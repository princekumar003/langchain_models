from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model="gpt-5.4-mini", temperature=0.7)
result=model.invoke("who is salman khan?")
print(result.content)
