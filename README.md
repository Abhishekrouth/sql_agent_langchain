# AI SQL Agent: LangChain

This is a flask based AI SQL agent built using LangChain and gemini-2.5-flash. User can ask questions in natural language
and get response from the SQLite database. This agent uses Google Generative AI: Gemini to understand the question, generate SQL queries, execute them on the database, and return in a string format.

## Features:

1. engine: To create a database named: library.db using create_engine
2. db: To connect with the SQLite database: library.db using SQLDatabase.from_uri
3. ChatGoogleGenerativeAI: To initialise LLM (Gemini)
4. '/query' POST: To process a system prompt and create an agent which take the input and  
answers the queries from the library.db
5. SQLDatabaseToolkit: Enabled the gemini to connect with sql using natural language of the user
6. create_agent: Creates agent with the help of models, tools and system prompt.
7. system_prompts: Prompt for the agent on how to execute the natural language questions into
sql queries. Also to avoid any DML tasks.

## Technogoies used:

1. Flask
2. LangChain
3. SQLAlchemy
4. SQLite
5. Streamlit
6. gemini-2.5-flash

### Sample Outputs:

1. Using POSTMAN:

![alt text](output_images/output_1.png)

![alt text](output_images/output_2.png)

2. Using Streamlit:

![alt text](output_images/streamlit.png)

![alt text](output_images/Streamlit2.png)
