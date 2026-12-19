
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(title="ChatGroq API")

# Input Schema
class UserInput(BaseModel):
    query: str = Field(..., min_length=1)

# Prompt Template
prompt = PromptTemplate(
    template="Act as a helpful assistant. Respond to the following query:\n{query}",
    input_variables=["query"]
)

# LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

# Output Parser
parser = StrOutputParser()

# LCEL Chain
chain = prompt | model | parser


@app.get("/")
def home():
    return {
        "message": "Welcome to ChatGroq API"
    }


@app.post("/ask")
def ask_llm(input: UserInput):
    try:
        result = chain.invoke({"query": input.query})

        return JSONResponse(
            status_code=200,
            content={"AI": result}
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the response."
        )
