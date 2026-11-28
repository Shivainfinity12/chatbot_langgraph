
<h1 align="center">🤖 LangGraph Chatbot</h1>

<p align="center">
  <strong>Agentic AI Chatbot with Persistent Memory, Dynamic Tool Calling & Streaming Responses</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-Agentic_AI-1C3C3C" />
  <img src="https://img.shields.io/badge/LangChain-Framework-121212" />
  <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Groq-LLM_Inference-F55036" />
  <img src="https://img.shields.io/badge/SQLite-Persistent_Memory-003B57?logo=sqlite" />
  <img src="https://img.shields.io/badge/GPT--OSS-20B-412991" />
</p>

---



## 📌 Overview

Infinity Chatbot is an agentic AI chatbot built using LangGraph,
LangChain, Groq, and Streamlit, featuring dynamic tool calling,
persistent conversational memory, streaming responses, and
multi-conversation management.

Unlike traditional chatbots that rely solely on an LLM's internal
knowledge, Infinity Chatbot can dynamically interact with external
tools to search the web, retrieve information from Wikipedia,
perform mathematical calculations, and fetch stock market data.

The application uses a stateful graph-based architecture with
SQLite checkpointing, enabling users to resume previous
conversations across application restarts.

## ✨ Key Features

- **Agentic AI Architecture** — Stateful, graph-based execution
  powered by LangGraph.

- **Dynamic Tool Calling** — Automatically selects and executes
  relevant tools based on user queries.

- **Persistent Conversational Memory** — Stores conversation
  checkpoints in SQLite using LangGraph's SqliteSaver.

- **Real-Time Web Search** — Retrieves web information using
  DuckDuckGo.

- **Wikipedia Integration** — Accesses encyclopedic knowledge
  through Wikipedia.

- **Stock Market Data** — Fetches the latest available stock
  quotes using the Alpha Vantage API.

- **Mathematical Calculator** — Performs arithmetic operations
  with basic error handling.

- **Streaming Responses** — Displays generated responses
  incrementally through Streamlit.

- **Multi-Conversation Management** — Create, switch between,
  and resume independent conversation threads.

- **Tool Execution Indicators** — Displays tool-related status
  information within the chat interface.

- **LLM Inference with Groq** — Powered by OpenAI's GPT-OSS-20B
  model through Groq's OpenAI-compatible API.

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Frontend]
    UI --> S[LangGraph StateGraph]
    S --> C[Chat Node]
    C <--> L[GPT-OSS-20B via Groq]
    C --> D{Tool Call Required?}
    D -->|Yes| T[ToolNode]
    D -->|No| R[Final Response]

    T --> W[DuckDuckGo Search]
    T --> K[Wikipedia]
    T --> M[Calculator]
    T --> F[Alpha Vantage API]

    W --> C
    K --> C
    M --> C
    F --> C

    S <--> P[SQLite Checkpointer]
    P <--> DB[(chatbot.db)]

    R --> UI
```

### Agent Execution Workflow

1. The user submits a message through the Streamlit interface.
2. LangGraph restores the conversation state using its thread ID.
3. The chat node processes the message using GPT-OSS-20B.
4. The model determines whether external tools are required.
5. Conditional routing directs execution to the ToolNode.
6. Tool results are appended to the conversation state.
7. The model processes the results and generates a response
   or requests additional tools.
8. The response is streamed to the frontend.
9. Conversation checkpoints are persisted in SQLite.

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.12+ | Core programming language |
| LangGraph | Stateful AI agent orchestration |
| LangChain | LLM and tool integration |
| GPT-OSS-20B | Large language model |
| Groq | LLM inference provider |
| Streamlit | Interactive chat interface |
| SQLite | Persistent conversation storage |
| SqliteSaver | LangGraph state checkpointing |
| DuckDuckGo | Web search |
| Wikipedia API | Knowledge retrieval |
| Alpha Vantage | Stock market data |
| Requests | External HTTP API calls |
| Python-dotenv | Environment variable management |
| uv | Dependency and environment management |

## 🔧 Available Tools

| Tool | Description | Example Query |
|------|-------------|---------------|
| DuckDuckGo Search | Retrieves information from the web | What are the latest developments in AI? |
| Wikipedia | Retrieves encyclopedic information | Explain quantum computing |
| Calculator | Performs arithmetic operations | Calculate 245 multiplied by 36 |
| Stock Price | Fetches available stock quotes | What is the stock price of NVIDIA? |

The calculator supports addition, subtraction, multiplication,
and division, including division-by-zero error handling.

## 🧠 Persistent Memory and Conversation Management

Infinity Chatbot implements thread-based conversational memory
using LangGraph's checkpointing mechanism.

Each conversation is associated with a unique UUID-based
`thread_id`, which identifies its stored graph state.

```mermaid
flowchart LR
    A[Conversation 1] --> B[Thread ID 1]
    C[Conversation 2] --> D[Thread ID 2]
    E[Conversation 3] --> F[Thread ID 3]

    B --> G[(SQLite Database)]
    D --> G
    F --> G
```

### Memory Capabilities

- Persistent conversation checkpoints.
- Independent conversation threads.
- Context-aware follow-up responses within a thread.
- Retrieval of previously stored conversations.
- Conversation restoration after application restarts.
- Switching between conversations through the sidebar.

The backend uses `SqliteSaver` to persist graph state, while
`retrieve_all_threads()` discovers stored conversation IDs.

## 📂 Project Structure

The final implementation is organized around the following files:

```text
chatbot_langgraph/
│
├── langgraph_tool_backend.py      # Final AI agent backend
├── streamlit_frontend_tool.py     # Final Streamlit frontend
│
├── chatbot.db                    # SQLite checkpoint database
├── pyproject.toml                # Project dependencies
├── uv.lock                       # Dependency lock file
├── .python-version               # Python version configuration
├── .gitignore                    # Git ignore rules
└── README.md                     # Project documentation
```

The repository also contains earlier experimental implementations
covering basic chat, streaming, threading, database persistence,
and LangGraph fundamentals.

### Backend — `langgraph_tool_backend.py`

Responsible for:

- LLM initialization and configuration.
- External tool definitions and registration.
- LangGraph state management.
- Conditional tool routing.
- Tool execution and response generation.
- SQLite checkpointing.
- Conversation thread retrieval.

### Frontend — `streamlit_frontend_tool.py`

Responsible for:

- Interactive chat interface.
- Streamlit session state management.
- Creating new conversations.
- Loading previous conversations.
- Streaming assistant responses.
- Displaying tool status indicators.
- Sidebar-based conversation navigation.

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- Git
- uv package manager
- Groq API key
- Internet connection for external tools

### 1. Clone the Repository

```bash
git clone https://github.com/Shivainfinity12/chatbot_langgraph.git
cd chatbot_langgraph
```

### 2. Install Dependencies

Install the project's dependencies using uv:

```bash
uv sync
```

Alternatively, install the core runtime dependencies in a
Python virtual environment:

```bash
pip install langgraph langgraph-checkpoint-sqlite langchain \
langchain-core langchain-openai langchain-community \
streamlit python-dotenv requests duckduckgo-search ddgs wikipedia
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your Groq API key from:

https://console.groq.com/keys

For secure stock API configuration, obtain your own Alpha Vantage
API key:

https://www.alphavantage.co/support/#api-key

The current stock tool contains a hardcoded API credential.
Before using or deploying the application, rotate that credential,
move the replacement key into `.env`, and update the backend
to read it using `os.getenv()`.

```env
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key
```

### 4. Run the Application

Using uv:

```bash
uv run streamlit run streamlit_frontend_tool.py
```

Or using an activated Python environment:

```bash
streamlit run streamlit_frontend_tool.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 💬 Example Queries

### General Conversation

- Explain the difference between LangChain and LangGraph.
- How do transformer models work?
- Explain retrieval-augmented generation.

### Web Search

- What are the latest developments in generative AI?
- Find recent updates about open-source language models.

### Wikipedia

- Explain the history of artificial intelligence.
- Tell me about Alan Turing.

### Stock Market

- What is the latest available stock price of Apple?
- Fetch the stock quote for NVIDIA.

### Calculator

- Calculate 125 multiplied by 48.
- What is 9876 divided by 12?

### Conversational Memory

```text
User: My favorite programming language is Python.

Assistant: Got it! Python is your favorite programming language.

User: What is my favorite programming language?

Assistant: Your favorite programming language is Python.
```

This illustrates how the agent can retain context within
the same conversation thread.

## 🔄 LangGraph State Management

The agent maintains conversation state using a TypedDict
with LangGraph's `add_messages` reducer.

```python
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
```

The graph consists of two primary nodes:

- `chat_node` — Processes messages and determines whether
  tools are needed.
- `tools` — Executes tools requested by the language model.

Conditional edges allow the agent to alternate between
reasoning and tool execution until a final response is generated.

```python
graph = StateGraph(ChatState)

graph.add_node("chat_node", chat_node)
graph.add_node("tools", tool_node)

graph.add_edge(START, "chat_node")
graph.add_conditional_edges("chat_node", tools_condition)
graph.add_edge("tools", "chat_node")

chatbot = graph.compile(checkpointer=checkpointer)
```

## 🎯 Technical Highlights

This project demonstrates practical implementation of:

- Agentic AI and LLM application development.
- Stateful graph-based agent orchestration.
- Dynamic tool calling and conditional execution.
- Persistent conversational memory.
- LLM response streaming.
- External API integration.
- Multi-thread conversation management.
- Python backend development.
- Interactive AI application development.

## 🔒 Security and Current Limitations

- API credentials should be stored in environment variables.
- Conversation data is stored locally in SQLite.
- Stock quotes depend on API availability and subscription limits.
- External tools may be subject to rate limits.
- Authentication and user-level data isolation are not implemented.
- The current application is intended for local development.
- Local database files should not be committed to public repositories.

## 🔮 Future Enhancements

- [ ] Retrieval-Augmented Generation (RAG)
- [ ] PDF and document-based question answering
- [ ] Semantic long-term memory
- [ ] Vector database integration
- [ ] Voice-based interaction
- [ ] MCP tool integration
- [ ] User authentication and data isolation
- [ ] FastAPI backend
- [ ] React-based frontend
- [ ] Conversation summarization and context optimization
- [ ] Docker support and cloud deployment
- [ ] LangSmith tracing and agent evaluation

## 🤝 Contributing

Contributions, suggestions, and feature requests are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a pull request.

## 👨‍💻 Author

**Shiva Infinity**

AI/ML Developer | Full-Stack Developer | Generative AI Enthusiast

- GitHub: https://github.com/Shivainfinity12

---

⭐ If you find this project useful, consider giving it a star!

**Built with Python, LangGraph, and a passion for Agentic AI.**
