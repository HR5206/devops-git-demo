"""
Simple DevOps Demo Application
Part of Elevate Labs DevOps Internship - Task 4
"""


def greet(name: str = "DevOps Engineer") -> str:
    """Return a friendly greeting message."""
    return f"Hello, {name}! Welcome to the Git + DevOps demo project."


def main() -> None:
    print(greet())
    print("This project demonstrates Git best practices:")
    print("  - Branching strategy (main / dev / feature)")
    print("  - Meaningful commits")
    print("  - Pull Requests")
    print("  - Tags & .gitignore")


if __name__ == "__main__":
    main()
