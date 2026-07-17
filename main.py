from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate 
from dotenv import load_dotenv
from prompt_template import *

import streamlit as st
load_dotenv()


#--------------model------------------------------------------------------
llm = ChatGroq(model="llama-3.1-8b-instant")


#--------------streamlit interface----------------------------------------- 
st.header("Seora Chat")

user_query = st.text_input("Write your query...")
model_type = st.selectbox(
    "Select model:",
    ["seora-1","seora-2","seora-2.5","seora-2.5-pro"]
)


#--------------"Go" Button ------------------------------------------ 
if st.button("Go"):
    if not user_query.strip():
        st.warning("Please,write your question to get answer..")
    else:
        prompt = prompt_template.format(
            user_query=user_query,
            behavior=MODEL_BEHAVIOR[model_type]
        )

        try:
            response = llm.invoke(prompt)
            st.write(response.content)
        except Exception as e:
            st.error(f"Error: {e}")
