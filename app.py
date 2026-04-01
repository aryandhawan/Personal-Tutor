import streamlit as st
import requests
import uuid

# --- 1. Configuration ---
API_URL = "http://127.0.0.1:8000/generate_response"

st.set_page_config(page_title="Personal AI Tutor", page_icon="🎓")

# --- 2. Sidebar Settings ---
with st.sidebar:
    st.title("⚙️ Tutor Settings")
    
    # Model Selection (Make sure these match what you have in Ollama)
    model_option = st.selectbox(
        "Choose LLM Model:",
        ("llama3", "gemma3", "codellama", "phi3"),
        index=0
    )
    
    # Mode Selection (Must match your PROMPT_LIBRARY keys)
    mode_option = st.selectbox(
        "Tutor Mode:",
        ("dsa", "ml", "coding"),
        index=0
    )
    
    # Session ID Management
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())[:8] # Random 8-char ID
    
    current_sid = st.text_input("Session ID (Memory Key):", value=st.session_state.session_id)
    
    if st.button("🗑️ Clear Chat History"):
        # Optional: Call your DELETE endpoint here
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())[:8]
        st.rerun()

st.title("🎓 Your Socratic AI Tutor")
st.caption(f"Currently in **{mode_option.upper()}** mode using **{model_option}**")

# --- 3. Local Chat History (For UI Display) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages from the UI session state
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 4. The Chat Input & API Call ---
if prompt := st.chat_input("Ask your tutor a question..."):
    # Display user message in chat message container
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare payload for your FastAPI backend
    payload = {
        "session_id": current_sid,
        "model_name": model_option,
        "mode": mode_option,
        "query": prompt
    }

    with st.chat_message("assistant"):
        with st.spinner("Tutor is thinking..."):
            try:
                response = requests.post(API_URL, json=payload)
                if response.status_code == 200:
                    answer = response.json()["response"]
                    st.markdown(answer)
                    # Add assistant response to UI history
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
            except Exception as e:
                st.error(f"Could not connect to Backend: {e}")