
import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="ChatGroq AI",
    page_icon="🤖",
    layout="centered"
)

# FastAPI URL
API_URL = "http://127.0.0.1:8000/ask"

st.title("🤖 ChatGroq AI Assistant")
st.caption("Powered by FastAPI, LangChain and Groq")

st.divider()

# User Input
query = st.text_area(
    "Enter your query",
    placeholder="Ask me anything...",
    height=120
)

# Generate Response
if st.button("Generate Response", type="primary"):

    if not query.strip():
        st.warning("Please enter a query.")

    else:
        try:
            with st.spinner("Generating response..."):

                response = requests.post(
                    API_URL,
                    json={"query": query},
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json()

                    st.subheader("AI Response")
                    st.write(result["AI"])

                else:
                    st.error(f"API Error: {response.status_code}")
                    st.write(response.text)

        except requests.exceptions.ConnectionError:
            st.error("Unable to connect to FastAPI. Start your backend first.")

        except requests.exceptions.Timeout:
            st.error("Request timed out. Please try again.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()

st.caption("Build by Uttam! ❤️")
