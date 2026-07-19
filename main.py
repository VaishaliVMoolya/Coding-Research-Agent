from agent import CodingResearchAgent


def main():

    print("=" * 60)
    print("Coding Research Agent")
    print("=" * 60)

    repo = input("\nEnter GitHub Repository URL:\n> ")

    question = input("\nAsk a Question:\n> ")

    agent = CodingResearchAgent()

    answer = agent.answer_question(repo, question)

    print("\nAnswer:\n")
    print(answer)


if __name__ == "__main__":
    main()