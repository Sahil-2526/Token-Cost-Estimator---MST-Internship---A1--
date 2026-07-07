import streamlit as st
import math
st.title("Token Cost Extimator")
st.write("Welcome to the world where you know how much your each message (prompt) cost . . .")
user_name = st.text_input("May I have your name, please ???")
user_msg = st.text_input("Please type your message below . . .")

if st.button("Transmit") :
    if user_name == "" :
        st.error("!!! Please provide your name !!!")
    elif user_msg == "" :
        st.warning("!!! Please type a message to transmit !!!")
    else :
        st.success(f"Transmission Successfull !!! Greetings.  \n{user_name} we have received your message :- {user_msg} ")
        msg_length = len(user_msg)
        token_count = math.ceil(msg_length/4)
        st.info(f"System Check : Your message will consume approximately {token_count} tokens from our context window.")