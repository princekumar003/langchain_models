from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

from sqlalchemy import text
os.environ["HF_HOME"] = "C:/Users/PRINCE KUMAR/OneDrive/Desktop/langchain_models/2.ChatModels/huggingface_cache"
llm=HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task='text-generation',
    pipeline_kwargs=dict(max_length=512, temperature=0.7, top_k=50, top_p=0.95, repetition_penalty=1.2)
)
model = ChatHuggingFace(llm=llm)
result = model.invoke("who is salman khan?")
print(result.content)