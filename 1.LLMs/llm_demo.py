from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.7
)

result = llm.invoke("Hello, how are you today?")

print(result.content)