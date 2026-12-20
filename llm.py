# Prompt Template
from config.configs import PromptTemplate,ChatGroq,StrOutputParser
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