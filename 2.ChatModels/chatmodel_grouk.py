from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()



model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

response = model.invoke("Hello, how are you?")

print(response.content)
