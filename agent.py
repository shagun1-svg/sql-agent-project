import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent

# Step 1: Load your API key from .env
load_dotenv()
print("API Key loaded:", os.getenv("GROQ_API_KEY"))

# Step 2: Connect to your SQLite database
db = SQLDatabase.from_uri("sqlite:///school.db")
print("📂 Tables in database:", db.get_usable_table_names())

# Step 3: Set up the Language Model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# Step 4: Create the SQL Agent
agent = create_sql_agent(
    llm=llm,
    db=db,
    verbose=True,
    agent_type="openai-tools",
)

# Step 5: Chat Loop
print("\n🤖 SQL Agent ready! Ask me anything about the school database.")
print("   Type 'quit' to exit.\n")

while True:
    question = input("You: ")
    if question.lower() in ["quit", "exit", "q"]:
        print("Goodbye!")
        break
    
    try:
        response = agent.invoke({"input": question})
        print(f"\n🤖 Agent: {response['output']}\n")
        print("-" * 50)
    except Exception as e:
        print(f"Error: {e}\n")