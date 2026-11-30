from google import genai
import os

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)
AI = input("Enter the Question:")
while AI:
    if AI =='exit':
        break;
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=AI
    )

print(response.text)

# from google import genai
# import os
# client = genai.Client(
#     api_key=os.environ["GEMINI_API_KEY"]
# )

# for model in client.models.list():
#     print(model.name)