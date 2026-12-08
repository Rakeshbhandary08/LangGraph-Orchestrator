
#connectiion the relation
graph_builder.add_edge(START,"chatBot");
graph_builder.add_conditional_edges("chatBot",evaluate_response)

graph_builder.add_edge("chatbot_big","endnode") #YES
graph_builder.add_edge("endnode",END) #NO

graph=graph_builder.compile()

result=graph.invoke({"user_query": "Hey, what is 2 + 2?"})
print(result)