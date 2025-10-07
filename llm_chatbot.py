import streamlit as st
from snowflake.snowpark.context import get_active_session
from typing import List

# Get the current credentials
session = get_active_session()

def main():
    # Write directly to the app
    st.title(f":speech_balloon: AI Assistant")

    show_source_code()
    config_options()
    init_messages()   
    new_message = st.chat_input("Ask me anything")
    display_messages(new_message)
    compute_response()

def show_source_code() -> None:
    """Potentially allow the user to see the source code"""
    mode = st.sidebar.selectbox("Mode", ["Chatbot", "Show source code"])
    if mode == "Show source code":
        with open(__file__) as input:
            st.code(input.read())
        st.stop()

def config_options() -> None:
    models = ['openai-gpt-4.1','claude-4-sonnet','claude-3-5-sonnet','snowflake-arctic', 'mistral-large2', 'reka-flash', 'mixtral-8x7b', 'llama3.1-405b', 'mistral-7b', 'gemma-7b', 'llama3-8b', 'llama3-70b', 'llama3.1-8b', 'llama3.3-70b']
    st.sidebar.selectbox("Model", models, key="model")
    st.sidebar.expander("Session State").write(st.session_state)
    st.sidebar.button("Clear conversation", key="clear_conversation")
    st.sidebar.checkbox("Show system messages", key="show_system_messages")

def init_messages() -> None:
    # role = "system" / "user" / "assistant"
    if st.session_state.clear_conversation or "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Reply your answer in markdown format."
            },
            {
                "role": "assistant",
                "content": "Hello! How can I help you?"
            },

        ]
        # st.session_state.new_message = ""

def display_messages(new_message) -> None:
    if new_message:
        st.session_state.messages.append({"role": "user", "content": new_message})
    for message in st.session_state.messages:
        role, content = message["role"], message["content"]
        if st.session_state.show_system_messages or not role == "system":
            st.chat_message(role).write(content)

def compute_response():
    if st.session_state.messages[-1]["role"] == "user":
        assistant_response = complete(format_prompt(st.session_state.messages))
        st.session_state.messages.append({"role": "assistant", "content": assistant_response})
        st.rerun()

def format_prompt(messages: List[dict]) -> str:
    """
    Convert messages to a simple conversational format that works with all models.
    """
    formatted_parts = []
    
    for msg in messages:
        role = msg["role"]
        content = msg["content"].strip()
        
        if role == "system":
            formatted_parts.append(f"System: {content}")
        elif role == "user":
            formatted_parts.append(f"User: {content}")
        elif role == "assistant":
            formatted_parts.append(f"Assistant: {content}")
    
    # Add prompt for next response
    formatted_parts.append("Assistant:")
    
    return "\n\n".join(formatted_parts)

def complete(prompt: str) -> str:
    model = st.session_state.model
    with st.spinner(f"{model} thinking..."):
        # Model name must be a string literal, so use f-string
        # This is safe because model comes from our predefined list in the UI
        sql = f"select snowflake.cortex.complete('{model}', ?) as response"
        x = session.sql(sql, params=[prompt])
        response = x.collect()[0]["RESPONSE"]
    return response

if __name__ == "__main__":
    main()