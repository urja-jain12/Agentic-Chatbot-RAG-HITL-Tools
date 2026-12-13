# from agentic_chatbot_db_backend import chatbot, get_all_threads
# from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
# import streamlit as st
# import uuid


# # Generate a unique thread ID for each new conversation
# def generate_thread_id():
#     return str(uuid.uuid4())


# # Add a new thread ID to the conversation list
# def add_thread(thread_id):

#     # Prevent the same thread from being added multiple times
#     if thread_id not in st.session_state["chat_threads"]:
#         st.session_state["chat_threads"].append(thread_id)


# # Create a completely new chat conversation
# def reset_chat():

#     # Generate and assign a new thread ID
#     st.session_state["thread_id"] = generate_thread_id()

#     # Clear the current chat messages from the UI
#     st.session_state["message_history"] = []

#     # Add the new thread to the conversation list
#     add_thread(st.session_state["thread_id"])


# # Load a previous conversation from the LangGraph checkpointer
# def load_conversation(thread_id):

#     # Get the saved state for the selected thread
#     state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})

#     # Return saved messages
#     # Return an empty list if no messages are available
#     return state.values.get("messages", [])


# # Display the main application title
# st.title("Agentic Chatbot with LangGraph")


# # Create message_history when the app runs for the first time
# if "message_history" not in st.session_state:
#     st.session_state["message_history"] = []


# # Create a thread ID when the app runs for the first time
# if "thread_id" not in st.session_state:
#     st.session_state["thread_id"] = generate_thread_id()


# # Create a list for storing all conversation thread IDs
# if "chat_threads" not in st.session_state:
#     st.session_state["chat_threads"] = get_all_threads()


# # Add the current thread to the conversation list
# add_thread(st.session_state["thread_id"])


# # ========================= Sidebar threading feature =========================

# # Display the sidebar title
# st.sidebar.title("My Conversations")


# # Create a button for starting a new conversation
# if st.sidebar.button("New Chat"):
#     # Reset the current chat and create a new thread
#     reset_chat()

#     # Rerun the Streamlit app to update the interface
#     st.rerun()


# # Display all conversation threads in reverse order
# # This shows the newest conversation first
# for thread_id in st.session_state["chat_threads"][::-1]:
#     # Create one sidebar button for every conversation
#     if st.sidebar.button(str(thread_id), key=thread_id):
#         # Set the selected thread as the current thread
#         st.session_state["thread_id"] = thread_id

#         # Load the messages saved under the selected thread
#         messages = load_conversation(thread_id)

#         # Temporary list for converting LangChain messages
#         # into Streamlit's required message format
#         temp_messages = []

#         # Loop through all saved messages
#         for message in messages:
#             # Check whether the message was sent by the user
#             if isinstance(message, HumanMessage):
#                 role = "user"

#             # Check whether the message was sent by the AI
#             elif isinstance(message, AIMessage):
#                 role = "assistant"

#             # Ignore other message types, such as ToolMessage
#             else:
#                 continue

#             # Convert the LangChain message into a dictionary
#             temp_messages.append({"role": role, "content": message.content})

#         # Replace the current UI history with the selected conversation
#         st.session_state["message_history"] = temp_messages

#         # Rerun the application to display the loaded messages
#         st.rerun()


# # ========================= Main chat interface =========================

# # Display all messages from the currently selected conversation
# for message in st.session_state["message_history"]:
#     # Create either a user chat bubble or assistant chat bubble
#     with st.chat_message(message["role"]):
#         # Display the message content
#         st.text(message["content"])


# # Create the chat input box
# user_input = st.chat_input("Type here")


# # Run this block after the user submits a message
# if user_input:
#     # Save the user's message in Streamlit session state
#     st.session_state["message_history"].append({"role": "user", "content": user_input})

#     # Display the user's message in the chat interface
#     with st.chat_message("user"):
#         st.text(user_input)

#     # Pass the current thread ID to LangGraph
#     # LangGraph uses this ID to save and retrieve conversation memory

#     CONFIG = {
#         "configurable": {"thread_id": st.session_state["thread_id"]},
#         "metadata": {"thread_id": st.session_state["thread_id"]},
#         "run_name": "chat_trace",
#     }

#     # Create the assistant chat-message container
#     with st.chat_message("assistant"):
#         # Stream the assistant response token by token
#         ai_message = st.write_stream(
#             # Return only the content of AI message chunks
#             message_chunk.content
#             # Stream messages from the LangGraph chatbot
#             for message_chunk, metadata in chatbot.stream(
#                 {
#                     # Send the latest user message to the chatbot
#                     "messages": [HumanMessage(content=user_input)]
#                 },
#                 # Use the current conversation thread
#                 config=CONFIG,
#                 # Stream individual message chunks
#                 stream_mode="messages",
#             )
#             # Display only AI messages
#             # This prevents tool and user messages from appearing
#             if isinstance(message_chunk, AIMessage)
#         )

#     # Save the complete assistant response in Streamlit session state
#     st.session_state["message_history"].append(
#         {"role": "assistant", "content": ai_message}
#     )


# def get_thread_title(thread_id):

#     messages = load_conversation(thread_id)

#     for message in messages:
#         if isinstance(message, HumanMessage):
#             title = str(message.content).strip()

#             if title:
#                 return title[:30] + ("..." if len(title) > 30 else "")

#     return "New Chat"


# from agentic_chatbot_db_backend import chatbot, get_all_threads
# from langchain_core.messages import HumanMessage, AIMessage
# import streamlit as st
# import uuid


# # ========================= Helper Functions =========================


# # Generate a unique thread ID for each new conversation
# def generate_thread_id():
#     return str(uuid.uuid4())


# # Add a new thread ID to the conversation list
# def add_thread(thread_id):
#     if thread_id not in st.session_state["chat_threads"]:
#         st.session_state["chat_threads"].append(thread_id)


# # Create a completely new chat conversation
# def reset_chat():
#     st.session_state["thread_id"] = generate_thread_id()
#     st.session_state["message_history"] = []
#     # add_thread(st.session_state["thread_id"])


# # Load a previous conversation from the LangGraph checkpointer
# def load_conversation(thread_id):
#     state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})
#     return state.values.get("messages", [])


# # Generate conversation title from first user message
# def get_thread_title(thread_id):
#     messages = load_conversation(thread_id)

#     for message in messages:
#         if isinstance(message, HumanMessage):
#             title = str(message.content).strip()

#             if title:
#                 return title[:30] + ("..." if len(title) > 30 else "")

#     return "New Chat"


# # Convert LangChain messages into Streamlit message format
# def convert_messages(messages):
#     temp_messages = []

#     for message in messages:
#         if isinstance(message, HumanMessage):
#             role = "user"
#         elif isinstance(message, AIMessage):
#             role = "assistant"
#         else:
#             continue

#         temp_messages.append({"role": role, "content": message.content})

#     return temp_messages


# # ========================= Main Application =========================

# st.title("Agentic Chatbot with LangGraph")


# # Initialize session state
# if "message_history" not in st.session_state:
#     st.session_state["message_history"] = []

# if "thread_id" not in st.session_state:
#     st.session_state["thread_id"] = generate_thread_id()

# if "chat_threads" not in st.session_state:
#     st.session_state["chat_threads"] = get_all_threads()


# # Add current thread to conversation list
# add_thread(st.session_state["thread_id"])


# # ========================= Sidebar =========================

# st.sidebar.title("My Conversations")


# # New Chat button
# if st.sidebar.button("＋ New Chat", use_container_width=True):
#     reset_chat()
#     st.rerun()


# # Display conversation history using titles
# for thread_id in st.session_state["chat_threads"][::-1]:
#     chat_title = get_thread_title(thread_id)

#     if st.sidebar.button(chat_title, key=thread_id, use_container_width=True):
#         st.session_state["thread_id"] = thread_id

#         messages = load_conversation(thread_id)

#         st.session_state["message_history"] = convert_messages(messages)

#         st.rerun()


# # ========================= Main Chat Interface =========================

# # Display current conversation messages
# for message in st.session_state["message_history"]:
#     with st.chat_message(message["role"]):
#         st.write(message["content"])


# # Chat input
# user_input = st.chat_input("Type here")


# if user_input:
#     # Save user message in UI history
#     st.session_state["message_history"].append({"role": "user", "content": user_input})

#     with st.chat_message("user"):
#         st.write(user_input)

#     # Current thread configuration
#     CONFIG = {
#         "configurable": {"thread_id": st.session_state["thread_id"]},
#         "metadata": {"thread_id": st.session_state["thread_id"]},
#         "run_name": "chat_trace",
#     }

#     # Generate and stream assistant response
#     with st.chat_message("assistant"):
#         ai_message = st.write_stream(
#             message_chunk.content
#             for message_chunk, metadata in chatbot.stream(
#                 {"messages": [HumanMessage(content=user_input)]},
#                 config=CONFIG,
#                 stream_mode="messages",
#             )
#             if isinstance(message_chunk, AIMessage)
#             and isinstance(message_chunk.content, str)
#         )

#     # Save assistant response in UI history
#     st.session_state["message_history"].append(
#         {"role": "assistant", "content": ai_message}
#     )


import sqlite3
import uuid

import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from agentic_chatbot_db_backend import chatbot, get_all_threads


# ========================= PAGE CONFIG =========================

st.set_page_config(page_title="Your AI Space", page_icon="✦", layout="wide")


# ========================= DATABASE =========================

DB_PATH = "chatbot.db"


def init_title_database():
    with sqlite3.connect(DB_PATH, timeout=30) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_titles (
                thread_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def get_next_title():
    with sqlite3.connect(DB_PATH, timeout=30) as conn:
        result = conn.execute("""
            SELECT MAX(CAST(SUBSTR(title, 10) AS INTEGER))
            FROM chat_titles
            WHERE title LIKE 'Untitled %'
        """).fetchone()

    return f"Untitled {(result[0] or 0) + 1}"


def save_thread(thread_id):
    with sqlite3.connect(DB_PATH, timeout=30) as conn:
        existing = conn.execute(
            "SELECT title FROM chat_titles WHERE thread_id = ?", (thread_id,)
        ).fetchone()

        if existing:
            return existing[0]

        title = get_next_title()

        conn.execute(
            "INSERT INTO chat_titles (thread_id, title) VALUES (?, ?)",
            (thread_id, title),
        )

        conn.commit()

    return title


def get_all_chat_records():
    with sqlite3.connect(DB_PATH, timeout=30) as conn:
        return conn.execute("""
            SELECT thread_id, title
            FROM chat_titles
            ORDER BY rowid DESC
        """).fetchall()


# ========================= THREAD FUNCTIONS =========================


def generate_thread_id():
    return str(uuid.uuid4())


def load_conversation(thread_id):
    try:
        state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})

        return state.values.get("messages", []) if state else []

    except Exception:
        return []


def convert_messages(messages):
    history = []

    for message in messages:
        if isinstance(message, HumanMessage):
            role = "user"

        elif isinstance(message, AIMessage):
            role = "assistant"

        else:
            continue

        if isinstance(message.content, str):
            history.append({"role": role, "content": message.content})

    return history


def create_new_chat():
    thread_id = generate_thread_id()
    save_thread(thread_id)

    st.session_state["thread_id"] = thread_id
    st.session_state["message_history"] = []


# ========================= INITIALIZATION =========================

init_title_database()

# Give existing checkpointed conversations titles
for existing_thread in get_all_threads():
    save_thread(existing_thread)


if "thread_id" not in st.session_state:
    create_new_chat()

elif "thread_id" not in st.session_state:
    create_new_chat()

elif not any(
    record[0] == st.session_state["thread_id"] for record in get_all_chat_records()
):
    save_thread(st.session_state["thread_id"])


if "message_history" not in st.session_state:
    st.session_state["message_history"] = convert_messages(
        load_conversation(st.session_state["thread_id"])
    )


# ========================= DESIGN / CSS =========================

st.markdown(
    """
<style>

/* Main app */
.stApp {
    background: #0d0d12;
    color: #f5f5f7;
}

/* Hide Streamlit decoration */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #15151d;
    border-right: 1px solid #292936;
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

/* Sidebar headings */
section[data-testid="stSidebar"] h1 {
    font-size: 1.45rem;
    font-weight: 750;
    letter-spacing: -0.7px;
}

/* Buttons */
.stButton > button {
    border-radius: 12px;
    border: 1px solid #343443;
    background: #20202b;
    color: #f5f5f7;
    font-weight: 550;
    transition: all 0.2s ease;
    min-height: 42px;
}

.stButton > button:hover {
    border-color: #a78bfa;
    color: #c4b5fd;
    background: #292538;
}

/* New chat button */
section[data-testid="stSidebar"] .stButton:first-of-type > button {
    background: linear-gradient(110deg, #8b5cf6, #6366f1);
    border: none;
    color: white;
    font-weight: 700;
}

/* Main title */
.main-title {
    font-size: 2.3rem;
    font-weight: 800;
    letter-spacing: -1.5px;
    text-align: center;
    margin-top: 2rem;
    margin-bottom: 0.3rem;
    background: linear-gradient(90deg, #c4b5fd, #f0abfc, #93c5fd);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #9696a8;
    text-align: center;
    font-size: 0.95rem;
    margin-bottom: 2.5rem;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #191923;
    border: 1px solid #292936;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 14px;
}

/* Chat input */
div[data-testid="stChatInput"] {
    border: 1px solid #454052;
    border-radius: 16px;
    background: #191923;
}

div[data-testid="stChatInput"]:focus-within {
    border-color: #a78bfa;
}

/* General text */
p {
    line-height: 1.65;
}

</style>
""",
    unsafe_allow_html=True,
)


# ========================= SIDEBAR =========================

st.sidebar.markdown("## ✦ your space")
st.sidebar.caption("YOUR PERSONAL AI COMPANION")

st.sidebar.markdown("---")

# Exactly ONE New Chat button
if st.sidebar.button("＋  New chat", key="new_chat_button", use_container_width=True):
    create_new_chat()
    st.rerun()


st.sidebar.markdown("### Recent conversations")

chat_records = get_all_chat_records()

for thread_id, title in chat_records:
    if st.sidebar.button(title, key=f"chat_{thread_id}", use_container_width=True):
        st.session_state["thread_id"] = thread_id

        st.session_state["message_history"] = convert_messages(
            load_conversation(thread_id)
        )

        st.rerun()


st.sidebar.markdown("---")
st.sidebar.caption("✦ Powered by LangGraph")


# ========================= MAIN CHAT =========================

st.markdown('<div class="main-title">Your AI Space ✦</div>', unsafe_allow_html=True)

if not st.session_state["message_history"]:
    st.markdown(
        '<div class="subtitle">'
        "Your thoughts, your space. What are we exploring today?"
        "</div>",
        unsafe_allow_html=True,
    )


# Display conversation
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ========================= CHAT INPUT =========================

user_input = st.chat_input("Message your AI companion...")


if user_input:
    # Display user message
    st.session_state["message_history"].append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # LangGraph configuration
    CONFIG = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "metadata": {"thread_id": st.session_state["thread_id"]},
        "run_name": "chat_trace",
    }

    # Generate response
    with st.chat_message("assistant"):
        try:
            ai_message = st.write_stream(
                message_chunk.content
                for message_chunk, metadata in chatbot.stream(
                    {"messages": [HumanMessage(content=user_input)]},
                    config=CONFIG,
                    stream_mode="messages",
                )
                if isinstance(message_chunk, AIMessage)
                and isinstance(message_chunk.content, str)
            )

            st.session_state["message_history"].append(
                {"role": "assistant", "content": ai_message}
            )

        except Exception as error:
            st.error(f"Something went wrong: {error}")
