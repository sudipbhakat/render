import streamlit as st
import requests
import json

# Page configuration
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

# Custom Styling
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #2d2d44 100%);
        color: white;
    }
    .stTextInput > div > div > input {
        background-color: #3d3d5c;
        color: white;
        border-radius: 10px;
    }
    .chat-bubble {
        padding: 15px;
        border-radius: 15px;
        margin-bottom: 10px;
        max-width: 80%;
    }
    .user-bubble {
        background-color: #007bff;
        align-self: flex-end;
    }
    .ai-bubble {
        background-color: #444466;
        align-self: flex-start;
    }
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Chatbot")
st.caption("Powered by FastAPI & OpenAI")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is on your mind?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Prepare historical context (last 5 messages for brevity)
    history = st.session_state.messages[:-1]

    try:
        # Call FastAPI backend
        with st.spinner("Thinking..."):
            response = requests.post(
                "http://localhost:8000/chat",
                json={
                    "message": prompt,
                    "history": history
                }
            )
            
            if response.status_code == 200:
                ai_response = response.json().get("response", "Sorry, I couldn't process that.")
                
                # Display assistant response in chat message container
                with st.chat_message("assistant"):
                    st.markdown(ai_response)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": ai_response})
            else:
                st.error(f"Error from backend: {response.text}")
                
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the backend. Make sure the FastAPI server is running on port 8000.")
    except Exception as e:
        st.error(f"An error occurred: {e}")

# Sidebar for controls
with st.sidebar:
    st.header("Settings")
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    st.info("This chatbot uses FastAPI for the backend and Streamlit for the UI.")
