import streamlit as st
from backend import chatbot
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
import uuid


st.title(":blue[Personal chatbot] 🤖 ")

def generate_thread_id():
    thread_id=uuid.uuid4()
    return thread_id

# ****************************************** Session **********************************************
if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()


# ***************************************** Slider ui **********************************************

st.sidebar.title(':yellow[Chat History] 📜')

st.sidebar.button("New Chat")

st.sidebar.header(':red[My Conversation] 💬')

# ****************************************** Main UI *************************************************



for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input=st.chat_input("Type your message...")

if user_input:
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)
    # response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)
    CONFIG = {'configurable': {'thread_id': 'thread-1'}}
    #ai_message = response['messages'][-1].content
    #st.session_state['message_history'].append({'role':'assistant','content':ai_message})
    with st.chat_message('assistant'):
        ai_message=st.write_stream(
            message_chunk.content for message_chunk,metadata in chatbot.stream(
                {'messages':[HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode= 'messages'
            )
        )

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})


