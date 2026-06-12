from graph import graph


config = {
    "configurable": {
        "thread_id": "chethan-agent"
    }
}


while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    events = graph.stream(
        {
            "messages": [
                ("user", user_input)
            ]
        },
        config=config
    )

    for event in events:

        for node_name, node_output in event.items():

            print(f"\nNODE: {node_name}")

            messages = node_output["messages"]

            last_message = messages[-1]

            print(last_message)

            if hasattr(last_message, "tool_calls"):

                print("\nTOOL CALLS:")
                print(last_message.tool_calls)