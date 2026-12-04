from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages:Annotated[list,add_messages]

#create the node(function)
def chatBot(state:State):
    print('Inside chatbot node',state)
    return {"messages" : ['Hi, This is the message from Chatbot node']}

def sampleNode(state:State):
    print('Inside sampleNode node',state)
    return {"messages" : ['Hi, This is a sampleNode']}

graph_builder=StateGraph(State)

graph_builder.add_node("chatBot",chatBot)
graph_builder.add_node("sampleNode",sampleNode)

#Add the relationship
graph_builder.add_edge(START,"chatBot")
graph_builder.add_edge("chatBot","sampleNode")
graph_builder.add_edge("sampleNode",END)

graph=graph_builder.compile()

