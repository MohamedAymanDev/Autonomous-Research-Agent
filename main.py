from src.research import run_research


def main():
    print("=" * 60)
    print("       AUTONOMOUS RESEARCH AGENT")
    print("=" * 60)

    print("\nEnter your research topic below.")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("Research Topic: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("\nGoodbye!")
            break

        if not query:
            print("Please enter a valid research topic.")
            continue

        run_research(query)


if __name__ == "__main__":
    main()