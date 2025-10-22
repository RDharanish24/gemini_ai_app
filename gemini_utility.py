import os
import json
import google.generativeai as gen_ai
from dotenv import load_dotenv
load_dotenv()

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
gen_ai.configure(api_key=GOOGLE_API_KEY)

print(GOOGLE_API_KEY)
def load_model():
    gemini_pro=gen_ai.GenerativeModel("gemini-pro-latest")
    return gemini_pro
def gemini_vision_res(prompt,image):
    gemini_vision_model=gen_ai.GenerativeModel("gemini-2.5-pro")
    response=gemini_vision_model.generate_content([prompt,image])
    result=response.text
    return result
def embeding_res(input_text):
    embeding_model=gen_ai.embed_content(model="gemini-embedding-001",content=input_text
                                        ,task_type="retrieval_document")
    embedding_list=embeding_model["embedding"]
    return embedding_list
def ques_res(user_promt):
    gemini_pro=gen_ai.GenerativeModel("gemini-pro-latest")
    response=gemini_pro.generate_content(user_promt)
    result=response.text
    return result