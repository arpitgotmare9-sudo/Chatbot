import streamlit as st

message_history=[]

user_input=st.chat_input("Message Daal")

if user_input:
    message_history.append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)

    message_history.append({'role':'user','content':user_input})
    with st.chat_message('assistant'):
        st.text(user_input)
