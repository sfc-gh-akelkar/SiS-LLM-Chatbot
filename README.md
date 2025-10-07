# LLM Chatbot - Streamlit in Snowflake

A simple, elegant AI chatbot application built with Streamlit and powered by Snowflake Cortex AI. Chat with multiple state-of-the-art language models directly within Snowflake.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Snowflake](https://img.shields.io/badge/Snowflake-29B5E8?style=flat&logo=snowflake&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)

## ⚠️ Disclaimer

**This is not official Snowflake content.** This project is provided as-is for educational and demonstration purposes. Use at your own risk. The author and contributors are not responsible for any issues, costs, or damages that may arise from using this application. Please review Snowflake's terms of service and Cortex AI usage terms before deploying.

## Features

- 🤖 **Multiple AI Models**: Access 15+ language models including Claude, GPT-4, Llama 3, Mistral, and more
- 💬 **Conversational Interface**: Clean chat UI with full conversation history
- 🎨 **Markdown Support**: Properly formatted responses with code blocks, lists, and styling
- 🔍 **Source Code Viewer**: Inspect the app's source code directly from the sidebar
- 📊 **Session State Monitoring**: Debug and track your conversation state
- 🚀 **Built on Snowflake**: Secure, scalable, and fully hosted in Snowflake

## Supported Models

- **Claude 4**: `claude-4-opus`, `claude-4-sonnet`
- **Claude 3.5**: `claude-3-5-sonnet`
- **OpenAI**: `openai-gpt-4.1`
- **Llama 3**: `llama3.1-405b`, `llama3.3-70b`, `llama3.1-8b`, `llama3-70b`, `llama3-8b`
- **Mistral**: `mistral-large2`, `mistral-7b`
- **Others**: `snowflake-arctic`, `mixtral-8x7b`, `reka-flash`, `gemma-7b`

## Prerequisites

- Snowflake account with Cortex AI enabled
- Access to Streamlit in Snowflake
- `SNOWFLAKE.CORTEX_USER` database role granted to your user

## Installation

### 1. Set Up Snowflake Objects

```sql
-- Create database and schema
USE ROLE SYSADMIN;
CREATE DATABASE IF NOT EXISTS CHATBOT_DB;
CREATE SCHEMA IF NOT EXISTS CHATBOT_DB.APPS;

-- Create or use existing warehouse
CREATE WAREHOUSE IF NOT EXISTS CHATBOT_WH
  WAREHOUSE_SIZE = 'XSMALL'
  AUTO_SUSPEND = 60
  AUTO_RESUME = TRUE;
```

### 2. Deploy to Snowflake

1. Sign in to Snowsight
2. Navigate to **Projects** → **Streamlit**
3. Click **+ Streamlit App**
4. Configure:
   - **Name**: `LLM_Chatbot` (or your choice)
   - **Warehouse**: Select your warehouse
   - **App location**: Select database and schema
5. Copy and paste the contents of `llm_chatbot.py`
6. Click **Run**

### 3. Grant Access (Optional)

To share with other users:

```sql
-- Create a viewer role
CREATE ROLE IF NOT EXISTS CHATBOT_USERS;

-- Grant necessary privileges
GRANT USAGE ON DATABASE CHATBOT_DB TO ROLE CHATBOT_USERS;
GRANT USAGE ON SCHEMA CHATBOT_DB.APPS TO ROLE CHATBOT_USERS;
GRANT USAGE ON WAREHOUSE CHATBOT_WH TO ROLE CHATBOT_USERS;
GRANT USAGE ON STREAMLIT CHATBOT_DB.APPS.LLM_CHATBOT TO ROLE CHATBOT_USERS;

-- Assign role to users
GRANT ROLE CHATBOT_USERS TO USER <username>;
```

## Usage

### Basic Chat

1. Open the app in Snowsight
2. Select a model from the sidebar dropdown
3. Type your message in the chat input
4. Press Enter to send

### View Source Code

1. Click the **Mode** dropdown in the sidebar
2. Select **Show source code**
3. View and copy the code

### Clear Conversation

Click the **Clear conversation** button in the sidebar to start fresh.

### Debug Session State

Expand the **Session State** section in the sidebar to see:
- Current model
- Message count
- Full session state

## Architecture

```
┌─────────────────────────────────────────┐
│         Streamlit UI (Browser)          │
├─────────────────────────────────────────┤
│      Streamlit in Snowflake Runtime     │
├─────────────────────────────────────────┤
│         Snowflake Cortex AI             │
│  ┌────────────────────────────────┐     │
│  │  Multiple Language Models      │     │
│  │  (Claude, GPT, Llama, etc.)    │     │
│  └────────────────────────────────┘     │
└─────────────────────────────────────────┘
```

## Code Structure

```python
llm_chatbot.py
├── main()                    # App entry point
├── show_source_code()        # Display source code
├── config_options()          # Sidebar configuration
├── init_messages()           # Initialize chat history
├── display_messages()        # Render chat messages
├── compute_response()        # Generate AI responses
├── format_prompt()           # Format conversation for models
└── complete()                # Call Snowflake Cortex API
```

## Configuration

### Model Selection

Models are configured in `config_options()`:

```python
models = [
    'claude-4-opus',
    'openai-gpt-4.1',
    'claude-4-sonnet',
    # ... add or remove models
]
```

### System Prompt

Customize the AI behavior in `init_messages()`:

```python
{
    "role": "system",
    "content": "You are a helpful AI assistant. Reply your answer in markdown format."
}
```

## Resources

- [Snowflake Cortex AI Documentation](https://docs.snowflake.com/en/user-guide/snowflake-cortex/)
- [Streamlit in Snowflake Guide](https://docs.snowflake.com/en/developer-guide/streamlit/)
- [Streamlit Documentation](https://docs.streamlit.io/)

