import streamlit as st
import ollama
import json
import os

def main():
    st.title("🦾 Train Your AI Assistant")
    
    # Check login using query parameters
    if 'logged_in' not in st.session_state or not st.session_state.logged_in:
        st.warning("🚫 Please login first!")
        st.info("Start the app from the main page to access all features.")
        
        # Show instructions instead of trying to navigate
        st.markdown("""
        ### How to access training:
        1. **Stop this app** (Ctrl+C in terminal)
        2. **Run the main app**: `streamlit run app.py`
        3. **Login** with your account
        4. **Navigate** to the training page from there
        """)
        
        # Show current session state for debugging
        with st.expander("Debug Info"):
            st.write("Session state:", dict(st.session_state))
            
        return
    
    # If logged in, show training interface
    username = st.session_state.username
    st.success(f"Welcome to training, {username}! 🎯")
    
    st.markdown("---")
    
    # Training options (rest of your training code here)
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("🧠 Quick Training")
        
        with st.form("quick_train"):
            st.subheader("Teach me something!")
            user_question = st.text_input("What should I ask?")
            correct_answer = st.text_area("How should I respond?")
            
            if st.form_submit_button("Train Assistant"):
                if user_question and correct_answer:
                    # Save to training data
                    training_entry = {
                        "input": user_question,
                        "output": correct_answer
                    }
                    
                    # Append to training file
                    try:
                        with open("training_data.json", "r") as f:
                            data = json.load(f)
                    except:
                        data = []
                    
                    data.append(training_entry)
                    
                    with open("training_data.json", "w") as f:
                        json.dump(data, f, indent=2)
                    
                    st.success("Training example saved!")
                else:
                    st.error("Please fill in both fields")
    
    with col2:
        st.header("📚 Bulk Training")
        
        st.subheader("Upload Training Data")
        uploaded_file = st.file_uploader("Upload JSON training file", type=['json'])
        
        if uploaded_file:
            training_data = json.load(uploaded_file)
            st.success(f"Loaded {len(training_data)} training examples!")
            
            if st.button("Start Bulk Training"):
                with st.spinner("Training in progress..."):
                    # Save the training data
                    with open("bulk_training.json", "w") as f:
                        json.dump(training_data, f, indent=2)
                    st.success("Bulk training data saved!")
    
    st.markdown("---")
    st.header("🎯 Current Training Data")
    
    # Show existing training data
    try:
        with open("training_data.json", "r") as f:
            training_data = json.load(f)
        
        st.write(f"You have {len(training_data)} training examples:")
        
        for i, example in enumerate(training_data[-5:]):
            with st.expander(f"Example {i+1}: {example['input'][:50]}..."):
                st.write(f"**Q:** {example['input']}")
                st.write(f"**A:** {example['output']}")
                
    except:
        st.info("No training data yet. Add some examples above!")
    
    # Model management
    st.markdown("---")
    st.header("⚙️ Model Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Create Stark Assistant"):
            with st.spinner("Creating custom assistant..."):
                try:
                    # Create custom model
                    modelfile = """
FROM tinyllama:latest

SYSTEM \"\"\"
You are Stark's personal AI assistant. You are helpful, friendly, and knowledgeable.
You were created specifically for Stark and should refer to yourself as "Stark's AI Assistant".
You excel at programming and enjoy helping with technical projects.
\"\"\"

PARAMETER temperature 0.7
"""
                    ollama.create(model="stark-assistant", modelfile=modelfile)
                    st.success("Stark Assistant created successfully! 🎉")
                    st.info("You can now select 'stark-assistant' in the chat page.")
                except Exception as e:
                    st.error(f"Error creating assistant: {e}")
    
    with col2:
        # Show available models
        try:
            models = ollama.list()
            st.subheader("Available Models")
            for model in models['models']:
                st.write(f"• {model['name']}")
        except:
            st.error("Could not load models")
    
    # Instructions for navigation
    st.markdown("---")
    st.header("🔗 Navigation")
    st.markdown("""
    **To go back to chat:**
    1. Stop this app (Ctrl+C)
    2. Run: `streamlit run app.py`
    3. Login and go to the chat page
    
    **Or use the sidebar** in the main app to navigate between pages.
    """)

if __name__ == "__main__":
    main()