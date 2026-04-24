from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="models/gemini-flash-lite-latest",  # ✅ free-tier friendly
    temperature=0.3
)

response = model.invoke("Generate the code snake game through python")
print(response.content)
