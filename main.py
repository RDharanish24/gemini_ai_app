import streamlit as st
import os
from streamlit_option_menu import option_menu
from PIL import Image

from gemini_utility import (load_model,gemini_vision_res,embeding_res,ques_res)


st.set_page_config(
    page_title="gemini_Ai",
    page_icon="🤖",
    layout="centered"
)

with st.sidebar:
    selected=option_menu(menu_title="gemini_Ai",options=["chatbot","image captioning","embed text","ask questions"],
                         menu_icon="robot",icons=["chat-dots-fill",'image-fill',"textarea-t",'patch-question-fill'],
                         default_index=0)
def translate_for_streamlit():
    if user_role=="model":
        return "assistant"
    else:
        return user_role
if selected=="chatbot":
    model=load_model()
    if "chat_session " not in st.session_state:
        st.session_state.chat_session=model.start_chat(history=[])

    st.title("🤖chatbot")
    for message in st.session_state.chat_session.history:
        with st.chat_message(translate_for_streamlit(message.role)):
            st.markdown(message.parts[0].text)

    user_prompt=st.chat_input("ask gemini pro....")
    if user_prompt:
        st.chat_message("user").markdown(user_prompt)
        response=st.session_state.chat_session.send_message(user_prompt)
        with st.chat_message("assistant"):
            st.markdown(response.text)

if selected=="image captioning":
    st.title("caption generation")
    uploaded_image=st.file_uploader("upload an image....",type=["jpg","jpeg","png"])
    if st.button("generate caption"):
        image=Image.open(uploaded_image)
        col1,col2=st.columns(2)
        with col1:
            resized_image=image.resize((800,500))
            st.image(resized_image)
        default_prompt="write a caption for this image"

        caption=gemini_vision_res(default_prompt,image)
        with col2:
            st.info(caption)
if selected=="embed text":
    st.title("embed text")
    input_text=st.text_area(label="",placeholder="enter the text to get embedings")
    if st.button("get embeddings"):
        response=embeding_res(input_text)
        st.markdown(response)
if selected=="ask questions":
    st.title("ask questions")
    user_prompt=st.text_area(label="",placeholder="ask a question")
    if st.button("get answer"):
        response=ques_res(user_prompt)
        st.markdown(response)
