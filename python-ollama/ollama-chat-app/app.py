import streamlit as st
import hashlib
import json
import os

# Page configuration
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# User data file
USER_DATA_FILE = "users.json"

def load_users():
    """Load user data from JSON file"""
    if os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    """Save user data to JSON file"""
    with open(USER_DATA_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    """Register a new user"""
    users = load_users()
    
    if username in users:
        return False, "Username already exists!"
    
    users[username] = {
        "password_hash": hash_password(password),
        "chat_history": []
    }
    save_users(users)
    return True, "Registration successful!"

def verify_login(username, password):
    """Verify user login credentials"""
    users = load_users()
    
    if username not in users:
        return False, "User not found!"
    
    if users[username]["password_hash"] != hash_password(password):
        return False, "Invalid password!"
    
    return True, "Login successful!"

def main():
    st.title("🤖 AI Chat Assistant")
    st.markdown("---")
    
    # Initialize session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ""
    
    # If already logged in, show chat interface directly
    if st.session_state.logged_in:
        st.success(f"Welcome back, {st.session_state.username}!")
        if st.button("Go to Chat"):
            st.switch_page("pages/chat.py")
        return
    
    # Show login/register interface
    st.header("🔐 Login to Start Chatting")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Login")
        with st.form("login_form"):
            login_username = st.text_input("Username", key="login_username")
            login_password = st.text_input("Password", type="password", key="login_password")
            login_submit = st.form_submit_button("Login")
            
            if login_submit:
                if not login_username or not login_password:
                    st.error("Please fill in all fields!")
                else:
                    success, message = verify_login(login_username, login_password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.username = login_username
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    with col2:
        st.subheader("Register")
        with st.form("register_form"):
            reg_username = st.text_input("Username", key="reg_username")
            reg_password = st.text_input("Password", type="password", key="reg_password")
            confirm_password = st.text_input("Confirm Password", type="password", key="confirm_password")
            register_submit = st.form_submit_button("Register")
            
            if register_submit:
                if not reg_username or not reg_password:
                    st.error("Please fill in all fields!")
                elif reg_password != confirm_password:
                    st.error("Passwords don't match!")
                elif len(reg_password) < 4:
                    st.error("Password must be at least 4 characters!")
                else:
                    success, message = register_user(reg_username, reg_password)
                    if success:
                        st.success(message)
                        st.info("You can now login with your new account!")
                    else:
                        st.error(message)

if __name__ == "__main__":
    main()