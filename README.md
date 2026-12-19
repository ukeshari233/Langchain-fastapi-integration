# ChatGroq API

A lightweight AI-powered REST API built with **FastAPI, LangChain, and Groq**. It uses LangChain Expression Language (LCEL) to process user queries and generate AI responses using the `openai/gpt-oss-20b` model.

## Features

- **FastAPI:** High-performance REST API.
- **Groq LLM:** Fast AI responses using `openai/gpt-oss-20b`.
- **LangChain LCEL:** Composable AI pipeline using the pipe (`|`) operator.
- **Pydantic:** Request validation and data handling.
- **Environment Variables:** Secure API key management using `python-dotenv`.
- **API Documentation:** Interactive Swagger UI and ReDoc.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming Language |
| FastAPI | Backend API |
| LangChain | LLM Integration |
| Groq | LLM Provider |
| Pydantic | Data Validation |
| Uvicorn | ASGI Server |
| Python-dotenv | Environment Management |

## Project Structure

```text
ChatGroq-API/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd ChatGroq-API
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate the environment:

**Windows (PowerShell):**
```powershell
.\myenv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source myenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

## Run the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/ask` | Generate AI responses |

### 1. Welcome Endpoint

**GET /**

Returns a welcome message to verify that the API is running.

### 2. Ask AI Endpoint

**POST /ask**

Send a query and receive an AI-generated response.

**Request Body:**

```json
{
  "query": "Explain LangChain LCEL."
}
```

**Response:**

```json
{
  "AI": "LangChain Expression Language (LCEL) is a declarative way to build and compose AI pipelines..."
}
```

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## LangChain Pipeline

The application uses LangChain Expression Language (LCEL) to connect three components:

```python
chain = prompt | model | parser
```

**Pipeline Flow:**

```text
User Query
    ↓
PromptTemplate
    ↓
ChatGroq (GPT-OSS-20B)
    ↓
StrOutputParser
    ↓
AI Response
```

## Security

- Store API keys in `.env`.
- Never expose API keys in source code.
- Do not commit `.env` or virtual environment files.
- Add sensitive files to `.gitignore`.

## Future Improvements

- Add conversation history.
- Implement streaming responses.
- Add API authentication.
- Improve exception handling.
- Deploy the API to a cloud platform.

## Author

**Uttam Keshari**

- GitHub: [@ukeshari233](https://github.com/ukeshari233)

---

If you find this project useful, consider giving it a star!