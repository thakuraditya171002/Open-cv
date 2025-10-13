import streamlit as st
import wikipedia
import webbrowser

if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

def get_response(user):
    lower_inp=user.lower()
    if "open you tube" in lower_inp:
        webbrowser.open("https://www.youtube.com/")
    elif "open google" in lower_inp:
        webbrowser.open("https://www.google.com/")
    else:
        try:
            answer=wikipedia.summary(lower_inp)
            return answer
        except Exception:
            return "Something went wrong..!"
st.title("My Simple Chatbot ! 🤖 ")

user=st.chat_input("Hello how are you ?")
if user:
    st.session_state.chat_history.append(("user",user))
    response=get_response(user)
    st.session_state.chat_history.append(("boat",response))

for role, mesg in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(mesg)
