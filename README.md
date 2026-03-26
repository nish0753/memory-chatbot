# AI Chat Assistant with Memory 🧠

A professional FastAPI-based chatbot that remembers the full conversation context using LangChain and Google Gemini 2.5 Flash.

## 🚀 Features
- **Conversation Memory:** Remembers user details and past interactions within a session.
- **FastAPI Backend:** High-performance API using Pydantic for data validation.
- **Gemini 2.5 Flash:** State-of-the-art AI model for fast and smart responses.
- **Easy Deployment:** Ready to be pushed to GitHub and deployed to the cloud.

## 🏗️ Architecture
```mermaid
graph TD
    User(("👤 User"))
    API["🚀 FastAPI (/chat)"]
    History[("🧠 Message History")]
    LLM["✨ Gemini 2.5 Flash"]

    User -- "Sends Message" --> API
    API -- "Updates & Fetches" --> History
    History -- "Message Context" --> API
    API -- "Full Conversation" --> LLM
    LLM -- "AI Response" --> API
    API -- "Saves Response" --> History
    API -- "Final Reply" --> User
```

## 🛠️ Tech Stack
- **Language:** Python 3.12+
- **FrameWork:** FastAPI
- **AI Orchestration:** LangChain
- **LLM:** Google Gemini 2.5 Flash
- **Dependency Management:** `uv`

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd chat-memory
   ```

2. **Setup Environment Variables:**
   Create a `.env` file in the root directory and add your Google API Key:
   ```text
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

3. **Install Dependencies & Run:**
   Using `uv` (recommended):
   ```bash
   uv sync
   uv run uvicorn main:app --reload
   ```

## 🔌 API Usage

### Test the Chat
- **Endpoint:** `POST /chat`
- **Request Body:**
  ```json
  {
    "message": "Hi, my name is Nishant!"
  }
  ```
- **Documentation:** Interactive Swagger UI available at `http://127.0.0.1:8000/docs`

## 📝 Author
**Nishant**
