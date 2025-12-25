import streamlit as st
import ollama
import time
import json
import os

# Page configuration
st.set_page_config(
    page_title="AI Chat",
    page_icon="💬",
    layout="wide"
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

def load_user_chat_history(username):
    """Load chat history for specific user"""
    users = load_users()
    if username in users:
        return users[username].get("chat_history", [])
    return []

def save_user_chat_history(username, messages):
    """Save chat history for specific user"""
    users = load_users()
    if username in users:
        users[username]["chat_history"] = messages
        save_users(users)

def main():
    # Check if user is logged in
    if 'logged_in' not in st.session_state or not st.session_state.logged_in:
        st.warning("Please login first!")
        return
    
    username = st.session_state.username
    
    # Application title and description
    st.title(f"🤖 AI Chat Assistant")
    st.markdown(f"Welcome, **{username}**! Powered by **TinyLlama** running locally on your machine")
    
    # Load user-specific chat history
    if "messages" not in st.session_state:
        st.session_state.messages = load_user_chat_history(username)
    
    # Sidebar with controls and information
    with st.sidebar:
        st.header(f"👤 {username}")
        
        if st.button("🚪 Logout", use_container_width=True):
            # Save chat history before logout
            save_user_chat_history(username, st.session_state.messages)
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.messages = []
            st.rerun()
        
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            save_user_chat_history(username, [])
            st.rerun()
        
        st.markdown("---")
        st.header("📊 Chat Info")
        
        # Calculate statistics
        total_messages = len(st.session_state.messages)
        user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
        ai_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        
        st.metric("💬 Total Messages", total_messages)
        st.metric("👤 Your Messages", user_messages)
        st.metric("🤖 AI Responses", ai_messages)
        
        # Show recent messages preview
        if st.session_state.messages:
            st.markdown("---")
            st.header("📝 Recent Messages")
            for i, msg in enumerate(st.session_state.messages[-3:]):
                role_icon = "👤" if msg["role"] == "user" else "🤖"
                content_preview = msg["content"][:30] + "..." if len(msg["content"]) > 30 else msg["content"]
                st.caption(f"{role_icon} {msg['role'].title()}: {content_preview}")
        
        st.markdown("---")
        st.header("⚡ Speed Settings")
        
        # Fast model selection
        try:
            models = ollama.list()
            model_names = [model['name'] for model in models['models']]
            selected_model = st.selectbox(
                "Choose AI Model",
                model_names,
                index=model_names.index('tinyllama:latest') if 'tinyllama:latest' in model_names else 0
            )
        except:
            selected_model = 'tinyllama:latest'
        
        # Response length control for speed
        max_length = st.slider("Max Response Length", 50, 500, 200)
        
        st.markdown("---")
        st.header("ℹ️ How to Use")
        st.markdown("""
        1. Type your message in the chat box
        2. Press **Enter** to send
        3. Wait for the AI response
        4. Continue the conversation!
        """)
    
    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input - react to user input
    if prompt := st.chat_input("What would you like to know?"):
        # Display user message in chat message container
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            try:
                # Get FAST response from Ollama with optimized settings
                response = ollama.chat(
                    model=selected_model,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    options={
                        'temperature': 0.3,
                        'top_k': 20,
                        'top_p': 0.9,
                        'num_predict': max_length,
                        'num_thread': 4,
                        'repeat_penalty': 1.0,
                    }
                )
                assistant_response = response['message']['content']
                
                # Simulate stream of response with milliseconds delay
                for chunk in assistant_response.split():
                    full_response += chunk + " "
                    time.sleep(0.02)  # Faster typing effect
                    # Add a blinking cursor to simulate typing
                    message_placeholder.markdown(full_response + "▌")
                message_placeholder.markdown(full_response)
                
            except Exception as e:
                error_message = f"❌ Error: {str(e)}\n\nPlease make sure Ollama is running!"
                message_placeholder.markdown(error_message)
                assistant_response = error_message
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": assistant_response})
        
        # Save chat history to user file
        save_user_chat_history(username, st.session_state.messages)
        
        # Force a rerun to update the sidebar info
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: gray;">
        <p>Built with ❤️ using Streamlit + Ollama + TinyLlama</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()