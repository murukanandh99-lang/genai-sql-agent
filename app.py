import streamlit as st
import sqlite3
import pandas as pd
from langchain.chat_models import ChatOpenAI
from langchain.agents import create_sql_agent
from langchain.sql_database import SQLDatabase
from langchain.agents.agent_toolkits import SQLDatabaseToolkit

st.title("GenAI SQL Agent - Chat with Database")

db = SQLDatabase.from_uri("sqlite:///database.db")

llm = ChatOpenAI(temperature=0)

toolkit = SQLDatabaseToolkit(db=db, llm=llm)

agent = create_sql_agent(llm=llm, toolkit=toolkit)

question = st.text_input("Ask question about database")

if question:
    response = agent.run(question)
    st.write(response)
