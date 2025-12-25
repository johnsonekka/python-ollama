import streamlit as st
import subprocess
import sys

st.set_page_config(page_title="Training Launcher", layout="centered")
st.title("🦾 AI Assistant Training")

st.markdown("""
### Choose your training method:

**Option 1: Full App Training** (Recommended)
- Includes login system
- User-specific training
- Chat history integration

**Option 2: Direct Training** 
- Quick model creation
- Basic training only
""")

col1, col2 = st.columns(2)

with col1:
    if st.button("🚀 Full App Training", use_container_width=True):
        st.info("Run this command in terminal:")
        st.code("streamlit run app.py")
        st.write("Then login and navigate to Training page")

with col2:
    if st.button("⚡ Direct Training", use_container_width=True):
        # Simple training without login
        import ollama
        import json
        
        st.subheader("Quick Model Creation")
        
        if st.button("Create Stark Assistant"):
            try:
                modelfile = """
FROM tinyllama:latest
SYSTEM \"\"\"You are Stark's helpful AI assistant.\"\"\"
"""
                ollama.create(model="stark-assistant", modelfile=modelfile)
                st.success("✅ Stark Assistant created!")
                st.info("Run: `ollama list` to see your new model")
            except Exception as e:
                st.error(f"Error: {e}")