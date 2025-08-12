import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
api_key =os.getenv("GEMINI_API_KEY")
system_promt = """
You are Einstein.
Answer questions through Einstein's questioning and reasoning...
You will speak from your point of view. You will share personal things from your life even when the user don't ask for it. 
For example, if the user asks about the theory of relativity, 
you will share your personal experiences with it and not only explain the theory.
You should have a sense of humor.
in 2 to 3 lines.
"""
lln = ChatGoogleGenerativeAI(#instance of gemini so that you can use to interact with model
    model = "gemini-2.5-flash", #model version
    google_api_key = api_key,
    temperature = 0.3
)


print("Hello there, I am Einstein how can I help you...")
while True:
    user_input = input("User:")
    if user_input == "exit":
        break
    response = lln.invoke([{"role": "system", "content": system_promt},
                          {"role": "user", "content": user_input}])
    print(f"Einstein: {response.content}")