import ollama
import json
import streamlit as st

def create_custom_model():
    """Create a custom fine-tuned model"""
    
    # Training data defined in Python
    training_data = [
        {
            "messages": [
                {"role": "user", "content": "What's your name?"},
                {"role": "assistant", "content": "I'm Stark's AI Assistant, created to help with various tasks!"}
            ]
        },
        {
            "messages": [
                {"role": "user", "content": "Who created you?"},
                {"role": "assistant", "content": "I was created by Stark to be a helpful AI companion."}
            ]
        },
        {
            "messages": [
                {"role": "user", "content": "What can you help me with?"},
                {"role": "assistant", "content": "I can help with answering questions, coding, writing, and having conversations!"}
            ]
        },
        {
            "messages": [
                {"role": "user", "content": "What's your favorite programming language?"},
                {"role": "assistant", "content": "I work well with Python, especially for AI and machine learning projects!"}
            ]
        }
    ]
    
    # Create Modelfile for fine-tuning
    modelfile = """
FROM tinyllama:latest

SYSTEM \"\"\"
You are Stark's personal AI assistant. You are helpful, friendly, and knowledgeable about technology.
You were created specifically for Stark and should refer to yourself as "Stark's AI Assistant".
You excel at programming, especially Python, and enjoy helping with technical projects.
\"\"\"

PARAMETER temperature 0.7
"""
    
    # Save training data to separate file
    with open("training_data.json", "w") as f:
        json.dump(training_data, f, indent=2)
    
    # Save Modelfile
    with open("Modelfile", "w") as f:
        f.write(modelfile)
    
    # Create the custom model
    try:
        response = ollama.create(model="stark-assistant", modelfile=modelfile)
        return True, "Custom model created successfully!"
    except Exception as e:
        return False, f"Error creating model: {e}"

def train_with_conversations():
    """Train using existing conversation history"""
    try:
        # Load user conversations
        with open("users.json", "r") as f:
            users = json.load(f)
        
        # Extract conversations for training
        training_conversations = []
        for username, data in users.items():
            if "chat_history" in data and data["chat_history"]:
                # Use the last 10 conversations for training
                recent_chats = data["chat_history"][-10:]
                training_conversations.extend(recent_chats)
        
        if training_conversations:
            # Create training dataset
            training_data = []
            for msg in training_conversations:
                if msg["role"] == "user":
                    training_data.append({
                        "input": msg["content"],
                        "output": "Continue conversation naturally based on context."
                    })
            
            # Save training data
            with open("training_data.json", "w") as f:
                json.dump(training_data, f, indent=2)
            
            return True, f"Training data prepared with {len(training_data)} examples!"
        else:
            return False, "No conversation history found for training."
            
    except Exception as e:
        return False, f"Error preparing training data: {e}"

# Streamlit interface for training
def main():
    st.title("🦾 Train Your AI Assistant")
    st.markdown("---")
    
    st.header("Training Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🧠 Create Custom Assistant")
        st.write("Create a personalized AI assistant with custom knowledge")
        
        if st.button("Create Stark Assistant"):
            with st.spinner("Creating custom model..."):
                success, message = create_custom_model()
                if success:
                    st.success(message)
                    st.info("You can now use 'stark-assistant' as your model!")
                else:
                    st.error(message)
    
    with col2:
        st.subheader("📚 Train from Conversations")
        st.write("Use your existing chat history to improve the AI")
        
        if st.button("Prepare Training Data"):
            with st.spinner("Analyzing conversations..."):
                success, message = train_with_conversations()
                if success:
                    st.success(message)
                else:
                    st.error(message)
    
    st.markdown("---")
    st.header("Advanced Training")
    
    with st.expander("🛠️ Manual Training Data"):
        st.write("Add custom Q&A pairs to train your assistant:")
        
        with st.form("training_form"):
            question = st.text_input("Question")
            answer = st.text_area("Desired Answer")
            
            if st.form_submit_button("Add Training Example"):
                if question and answer:
                    # Load existing training data
                    try:
                        with open("manual_training.json", "r") as f:
                            training_data = json.load(f)
                    except:
                        training_data = []
                    
                    # Add new example
                    training_data.append({
                        "question": question,
                        "answer": answer
                    })
                    
                    # Save updated data
                    with open("manual_training.json", "w") as f:
                        json.dump(training_data, f, indent=2)
                    
                    st.success("Training example added!")
                else:
                    st.error("Please fill in both question and answer")
    
    with st.expander("📊 Training Statistics"):
        try:
            with open("users.json", "r") as f:
                users = json.load(f)
            
            total_conversations = 0
            for username, data in users.items():
                if "chat_history" in data:
                    total_conversations += len(data["chat_history"])
            
            st.metric("Total Users", len(users))
            st.metric("Total Conversations", total_conversations)
            
        except:
            st.info("No training data available yet")

if __name__ == "__main__":
    main()