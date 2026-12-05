from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from langchain_groq import ChatGroq

load_dotenv()

class State(TypedDict):
    messages:Annotated[list,add_messages]

llm=ChatGroq(model="openai/gpt-oss-20b")

#create the node(function)
def chatBot(state:State):
    print('\n\n Inside chatbot node',state)
    response=llm.invoke(state["messages"])
    return {"messages" : [response]}

def sampleNode(state:State):
    print('\n\n Inside sampleNode node',state)
    return {"messages" : ['Hi, This is a sampleNode']}

graph_builder=StateGraph(State)

graph_builder.add_node("chatBot",chatBot)
graph_builder.add_node("sampleNode",sampleNode)

#Add the relationship
graph_builder.add_edge(START,"chatBot")
graph_builder.add_edge("chatBot","sampleNode")
graph_builder.add_edge("sampleNode",END)

graph=graph_builder.compile()

updated_state=graph.invoke(State({"messages": ['Hi, what is Langgraph in short ']}))

print("\n\nUpdated_state",updated_state)

