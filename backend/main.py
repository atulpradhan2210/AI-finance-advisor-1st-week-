from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from langchain.prompts import PromptTemplate

#########################################################################################

class State(TypedDict):
    """it will tell about the state of the graph."""
    messages: Annotated[list,add_messages]
##########################################################################################



########################################################################################
## Load environment variables from a .env file and print the GOOGLE_API_KEY
from dotenv import load_dotenv
load_dotenv()
import os
print(os.getenv("GOOGLE_API_KEY"))

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro",api_key=os.getenv("GOOGLE_API_KEY"))

########################################################################################

def bott(state:State):
    """This is the bot function that will be used to generate the response."""
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages":response.content}

########################################################################################
class anotherState(TypedDict):
    """it will tell about the state of the graph."""
    messages: Annotated[list,add_messages] 

def suffer(another:anotherState):
    """This is the bot function that will be used to generate the response."""
    messages = another["messages"]
    response = llm.invoke(messages)
    return {"messages":response.content}


beeta = StateGraph(anotherState)
beeta.add_node("suffer",suffer)

beeta.add_edge(START,"suffer")
beeta.add_edge("suffer",END)

beetaa = beeta.compile()
beetaa


# response = beetaa.invoke({"messages": "how can i focus on my health? in 50 words."})

# print(response["messages"][-1].content)

########################################################################################


alfa =StateGraph(State)
alfa.add_node("bot",bott)

alfa.add_edge(START,"bot")
alfa.add_edge("bot",END)

alfaa = alfa.compile()
alfaa

####################################/##/##################################################

# response = alfaa.invoke({"messages": "how will is start tehnology startup? in 50 words."})

# print(response["messages"][-1].content)


####################################################
class state4inestment(TypedDict):
    messages :Annotated[list, add_messages]

templete = PromptTemplate(
    input_variables=["money","risk_level"],
    template="Provide an investment plan for an amount of {money} with a risk level of {risk_level}.",
)

def inestmentplan(state4inestment:state4inestment):
    """Generate investment plan based on user input."""
    messages = state4inestment["messages"]
    response = llm.invoke(messages)
    return {"messages":response.content}

graph4inestment = StateGraph(state4inestment)
graph4inestment.add_node("invest_plan", inestmentplan)
graph4inestment.add_edge(START, "invest_plan")
graph4inestment.add_edge("invest_plan", END)
beet= graph4inestment.compile()


####################################################


from fastapi import FastAPI,Request

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
def home():
    return {"message": "Welcome to the Lanngraph with Google Gemini-2.5-Pro LLM Backend! and i am atul"}

@app.post('/postt')
async def postdata(request: Request):
    data = await request.json()
    print("Received data:", data)  # Debug log

    # Extract messages properly
    messages = data.get("messages", [])
    if not messages:
        return {"error": "No messages found"}

    # Pass correctly to LangGraph
    response = alfaa.invoke({"messages": messages})

    # Return the last AI message content
    return {"response": response["messages"][-1].content}

@app.post('/getinestment')
async def get_investment(request: Request):
    data = await request.json()
    print("Received data for investment:", data)  # Debug log

    # Extract messages properly
    messages = data.get("messages", [])
    if not messages:
        return {"error": "No messages found"}

    # Pass correctly to LangGraph
    response = beet.invoke({"messages": messages})

    # Return the last AI message content
    print("Investment Response:", response["messages"][-1].content)  # Debug log
    return {"recommendation": response["messages"][-1].content}
