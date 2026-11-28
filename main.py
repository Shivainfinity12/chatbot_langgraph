# This is your Python backend server.
# Save this as main.py
#
# --- Dependencies ---
# You will need to install these:
# pip install "fastapi[all]" uvicorn sse-starlette langgraph-tool-backend
#
# --- How to Run ---
# In your terminal, run:
# uvicorn main:app --reload
#
# This will start the server at http://127.0.0.1:8000

# 1. Import all your LangGraph logic
# (I've copied this from your 'chatbot.html' file)
# ----------------------------------------------------
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_core.tools import tool
from dotenv import load_dotenv
import sqlite3
import requests
import os
import json
from langchain_community.utilities import WikipediaAPIWrapper

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-oss-20b",
    openai_api_key=os.getenv("GROQ_API_KEY"),
    openai_api_base="https://api.groq.com/openai/v1"
)

search_tool = DuckDuckGoSearchRun(region="us-en")
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

@tool
def calculator(first_num: float, second_num: float, operation: str) -> dict:
    """
    Perform a basic arithmetic operation on two numbers.
    Supported operations: add, sub, mul, dev
    """
    try:
        if operation == "add":
            result = first_num + second_num
        elif operation == "sub":
            result = first_num - second_num
        elif operation == "mul":
            result = first_num * second_num
        elif operation == "dev":
            if second_num == 0:
                return {"error": "Division by zero is not allowed"}
            result = first_num/second_num
        else:
            return {"error": f"Unsupported operation '{operation}'"}
        
        return {"first_num": first_num, "second_num": second_num, "operation": operation, "result": result}
    except Exception as e:
        return {"error": str(e)}

@tool
def get_stock_price(symbol: str) -> dict:
    """
    Fetch latest stock price for a given symbol (e.g. "AAPL","TSLA")
    using Alpha Vantage with API key in the URL
    """
    url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey=X1BJ8U3A7WJGACBS"
    r = requests.get(url)
    return r.json()

tools = [search_tool, get_stock_price, calculator, wikipedia]
llm_with_tools = llm.bind_tools(tools)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    """LLM node that may answer or request a tool call."""
    messages = state['messages']
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

tool_node = ToolNode(tools)

conn = sqlite3.connect(database="chatbot.db", check_same_thread=False)
checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_node("tools", tool_node)
graph.add_edge(START, "chat_node")
graph.add_conditional_edges("chat_node", tools_condition)
graph.add_edge('tools', 'chat_node')

chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config["configurable"]["thread_id"])
    return list(all_threads)

# ----------------------------------------------------
# 2. Import FastAPI and create the API
# ----------------------------------------------------
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sse_starlette.sse import EventSourceResponse
import asyncio

app = FastAPI()

# Add CORS middleware to allow requests from your React app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods
    allow_headers=["*"], # Allows all headers
)

@app.get("/threads")
async def get_threads():
    """
    Retrieve all unique chat thread IDs.
    """
    return retrieve_all_threads()

@app.get("/threads/{thread_id}")
async def get_thread_messages(thread_id: str):
    """
    Retrieve all messages for a specific thread ID.
    """
    config = {"configurable": {"thread_id": thread_id}}
    state = chatbot.get_state(config=config)
    messages = state.values.get("messages", [])
    
    # Serialize messages to a JSON-friendly format
    serializable_messages = []
    for msg in messages:
        if isinstance(msg, HumanMessage):
            role = "user"
        elif isinstance(msg, AIMessage):
            role = "assistant"
        else:
            role = "system" # Or handle ToolMessage specifically
            
        serializable_messages.append({"role": role, "content": msg.content})
        
    return serializable_messages

@app.get("/chat/stream/{thread_id}")
async def stream_chat(thread_id: str, user_input: str):
    """
    Stream chat responses for a given thread and user input.
    This uses Server-Sent Events (SSE).
    """
    config = {"configurable": {"thread_id": thread_id}}
    
    async def event_generator():
        try:
            # The 'stream' method is a generator
            for message_chunk in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=config,
                stream_mode="messages",
            ):
                # Yield data in a format the frontend can parse
                if isinstance(message_chunk, ToolMessage):
                    data = {
                        "type": "tool_call",
                        "name": getattr(message_chunk, "name", "tool"),
                        "content": str(message_chunk.content)
                    }
                elif isinstance(message_chunk, AIMessage):
                    data = {
                        "type": "ai_message_chunk",
                        "content": message_chunk.content
                    }
                else:
                    continue # Skip other message types for this stream
                
                # Send the event
                yield f"data: {json.dumps(data)}\n\n"
                await asyncio.sleep(0.01) # Small delay to allow frontend to catch up
            
            # Send a final event to signal the end
            yield f"data: {json.dumps({'type': 'stream_end'})}\n\n"

        except Exception as e:
            print(f"Error during stream: {e}")
            yield f"data: {json.dumps({'type': 'error', 'content': str(e)})}\n\n"

    return EventSourceResponse(event_generator())

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
