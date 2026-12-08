from dotenv import load_dotenv;
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from typing_extensions import TypedDict
from typing import Optional,Literal

load_dotenv()


small_llm=ChatGroq(model="openai/gpt-oss-20b")
big_llm=ChatGroq(model="openai/gpt-oss-120b")

class State(TypedDict):
    user_query:str;
    llm_output:Optional[str];


#create the node
def chatBot(state:State):
    print("Chatbot Node",state)
    response=small_llm.invoke(state["user_query"])
    return {"llm_output":response.content}

#evaluation -> conditional edges
def evaluate_response(state:State)->Literal["chatbot_big","endnode"]:
    verdict=small_llm.invoke(
        f"Question: {state['user_query']}\n"
        f"Answer: {state['llm_output']}\n"
        "Is this answer correct and complete? Reply only YES or NO."
    ).content.strip().upper()
    
    print("Evaluating  Node",state)

    if verdict.startswith("YES"):
        return "endnode"
    return "chatbot_big"

#create the chatbot big node
def chatbot_big(state:State):
    print("Chatbot_Big Node",state)
    response=big_llm.invoke(state["user_query"])
    return {"llm_output":response.content}

def endnode(state:State):
    print("Endnode Node",state)
    print('Final Answer',state["llm_output"])
    return {}

#Added the created nodes
graph_builder=StateGraph(State)

graph_builder.add_node("chatBot",chatBot)
graph_builder.add_node("chatbot_big",chatbot_big)
graph_builder.add_node("endnode",endnode)

#connectiion the relation
graph_builder.add_edge(START,"chatBot");
graph_builder.add_conditional_edges("chatBot",evaluate_response)

graph_builder.add_edge("chatbot_big","endnode") #YES
graph_builder.add_edge("endnode",END) #NO

graph=graph_builder.compile()

result=graph.invoke({"user_query": "Hey, what is 2 + 2?"})
print(result)