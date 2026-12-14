import streamlit as st
from backend import chatbot
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

st.title("Personal Chatbot")

if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input=st.chat_input("Message Daal")

if user_input:
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message('user',avatar='🧑'):
        st.text(user_input)
    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)

    ai_message = response['messages'][-1].content
    st.session_state['message_history'].append({'role':'assistant','content':ai_message})
    with st.chat_message('assistant',avatar='🤖'):
        st.text(ai_message)



