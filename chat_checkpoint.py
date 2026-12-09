from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from langchain_groq import ChatGroq


#new import
from pymongo import MongoClient
from langgraph.checkpoint.mongodb import MongoDBSaver

load_dotenv()

class State(TypedDict):
    messages:Annotated[list,add_messages]

llm=ChatGroq(model="openai/gpt-oss-20b")

#create the node(function)
def chatBot(state:State):
    response=llm.invoke(state["messages"])
    return {"messages" : [response]}


graph_builder=StateGraph(State)
graph_builder.add_node("chatBot",chatBot)

#Add the relationship
graph_builder.add_edge(START,"chatBot")
graph_builder.add_edge("chatBot",END)

# Connect to your Docker MongoDB and create the checkpointer
client=MongoClient("mongodb://admin:admin@localhost:27017")
checkpointer=MongoDBSaver(client)

graph=graph_builder.compile(checkpointer=checkpointer)
config={"configurable":{"thread_id":"rakesh"}}

result=graph.invoke({"messages": [("user",'do you know my name ? ')]},config)


print("\n\nUpdated_state",result["messages"][-1].content)


#Different thread → it does NOT remember
other={"configurable":{"thread_id":"ravi"}}
response=graph.invoke({"messages":[("user","what is checkpointing")]},other)

print("\n\nother response",response["messages"][-1].content)