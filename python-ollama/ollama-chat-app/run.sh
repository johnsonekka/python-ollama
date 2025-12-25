cat > run_app.sh << 'EOF'
#!/bin/bash
cd ~/Desktop/python-ollama/ollama-chat-app

# Check if venv exists, if not create it
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python -m venv .venv
    .venv/bin/pip install streamlit ollama
fi

echo "Starting AI Chat Assistant..."
echo "Open: http://localhost:8501"
.venv/bin/python -m streamlit run app.py
EOF

chmod +x run_app.sh

# Run it
./run_app.sh