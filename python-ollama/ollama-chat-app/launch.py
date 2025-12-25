import streamlit as st

st.set_page_config(page_title="Launcher", page_icon="🚀")
st.title("🚀 AI Chat App Launcher")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔐 Login/Register", use_container_width=True):
        st.switch_page("app.py")

with col2:
    if st.button("💬 Chat", use_container_width=True):
        st.switch_page("pages/chat.py")

with col3:
    if st.button("🦾 Train", use_container_width=True):
        st.switch_page("pages/train.py")