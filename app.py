from flask import Flask, request, jsonify
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from sqlalchemy import create_engine


app = Flask(__name__)
load_dotenv()

engine = create_engine("sqlite:///library.db")

db = SQLDatabase.from_uri("sqlite:///library.db")

gemini_api_key = os.getenv("GEMINI_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=gemini_api_key)

@app.route('/', methods = ['GET'])
def home(): 
    return "SQLAgent is running"

@app.route('/query', methods = ['POST'])
def ask_query():
    data = request.get_json()
    query = data.get('query')

    toolkit = SQLDatabaseToolkit(db=db, llm=model)
    tools = toolkit.get_tools()

    system_prompt = """
    You are an agent designed to interact with a SQL database.
    Given an input question, create a correct {dialect} query to run, 
    then look at the results of the query and return the answer. 
    Unless the user specifies a specific number of examples they wish 
    to obtain, always limit your query to at most {top_k} results.

    Do not make any DML statements (INSERT, UPDATE, DELETE, DROP etc.) 
    to the database.

    To start you should always look at the tables in the database to see what you
    can query. Do not skip this step.

    Then you should query the schema of the most relevant tables.
    """.format(dialect=db.dialect, top_k=3)
    
    agent = create_agent(model,tools,system_prompt=system_prompt)

    response = agent.invoke(
        {
            "messages": [{
                "role": "user", 
                "content": query
                }]
        }
        )
    
    final_answer = response["messages"][-1].content[0]["text"]
    
    return jsonify({
        "response": final_answer
        })

if __name__ == "__main__":
    app.run(debug=True)
