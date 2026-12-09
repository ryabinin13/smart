from graph import graph
from langchain_core.messages import HumanMessage
from arduino import get_arduino

get_arduino() 



if __name__ == "__main__":
    config = {"configurable": {"thread_id": "user-1"}}

    try:

        while True:

            from arduino import check_state

            print("###################")
            print(check_state())
            print("###################")

            question = input("You: ")
            if question.strip() in {"exit", "quit"}:
                break

            result = graph.invoke(
                {"messages": [HumanMessage(content=question)], "led": True, "sense": True},
                config,
            )
            print("AI:", result["messages"][-1].content)

    finally:
        from arduino import close_arduino
        close_arduino()