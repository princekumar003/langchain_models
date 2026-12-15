from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()
model = ChatAnthropic(model="claude-3.0", temperature=0.7)
result=model.invoke("who is salman khan?")
print(result.content)