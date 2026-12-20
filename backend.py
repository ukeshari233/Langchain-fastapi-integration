from config.configs import *
from schemas import *
from llm import prompt,parser,model,chain

load_dotenv()

app = FastAPI(title="ChatGroq API")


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
