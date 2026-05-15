 #  SQL AI Agent

A conversational AI agent that answers natural language questions about a database — no SQL knowledge required!

##  What it does
Type a question in plain English like:
- "Who scored the highest in Math?"
- "Which students are in grade A?"
- "Who teaches English?"

The agent automatically writes the SQL, runs it, and gives you a human-friendly answer.

##  How it works
This project uses the **ReAct loop** (Reason + Act):
1. **Think** — understands your question
2. **Act** — queries the database using SQL tools
3. **Observe** — reads the result
4. **Respond** — gives you a clean answer in English

##  Built With
- Python
- LangChain
- Groq (Llama 3.3 70B)
- SQLite

##  How to Run

1. Clone the repo
2. Create a virtual environment:
python -m venv venv
venv\Scripts\activate
3. Install dependencies:
pip install langchain langchain-community langchain-groq python-dotenv
4. Create a `.env` file and add your Groq API key:
GROQ_API_KEY=your_key_here
5. Set up the database:
python setup_db.py
6. Run the agent:
python agent.py

##  What I Learned
- How AI agents work using the ReAct loop
- Tool use and function calling in LangChain
- SQLite database design with relationships
- Virtual environments and API key management
- Git version control
