from agent.agent import Agent


def main():

    agent = Agent()

    print("======================================")
    print(" Enterprise AI Knowledge Assistant")
    print("======================================")
    print("Type 'exit' to quit.\n")

    while True:

        user_question = input("You: ")

        if user_question.lower() == "exit":
            break

        answer = agent.run(user_question)

        print(f"\nAssistant: {answer}\n")


if __name__ == "__main__":
    main()
