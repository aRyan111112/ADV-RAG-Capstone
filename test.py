import os
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

# 1. Verify API key is set
if not os.environ.get("GOOGLE_API_KEY") and not os.environ.get("GEMINI_API_KEY"):
    print("❌ Error: GOOGLE_API_KEY or GEMINI_API_KEY is not set.")
    exit(1)

print("🔍 Testing Gemini models...\n")

# 2. Test Embedding Model (gemini-embedding-001)
try:
    embedder = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    vector = embedder.embed_query("Testing connection")
    print(f"✅ gemini-embedding-001 is WORKING! (Vector size: {len(vector)})")
except Exception as e:
    print(f"❌ gemini-embedding-001 FAILED:\n{e}")

print("-" * 40)

# 3. Test Chat Model (gemini-3.8-flash)
try:
    llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
    response = llm.invoke("Reply with only the word: OK")
    print(f"✅ gemini-3.8-flash is WORKING! (Reply: {response.content.strip()})")
except Exception as e:
    print(f"❌ gemini-3.8-flash FAILED:\n{e}")
