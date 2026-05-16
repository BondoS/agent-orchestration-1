import os
from manager import ManagerAgent

CODER_PROMPT = (
    "You are an expert Python engineer. When asked to write code, respond with:\n"
    "WRITE_FILE: <filename>\n<full file content>\n\n"
    "No markdown fences. Output the raw file content only."
)

TESTER_PROMPT = (
    "You are a QA engineer. When asked to verify a file, use READ_FILE: <filename> "
    "to read it. If the code looks correct and complete, respond with TASK_COMPLETE. "
    "If there are issues, describe them clearly."
)


def main():
    os.makedirs("skills", exist_ok=True)
    with open("skills/coder.md", "w") as f:
        f.write(CODER_PROMPT)
    with open("skills/tester.md", "w") as f:
        f.write(TESTER_PROMPT)

    print("=== Mini-Agent Workspace ===")
    user_input = input("What program should the team build? ")

    ceo = ManagerAgent()
    ceo.orchestrate(user_goal=user_input)


if __name__ == "__main__":
    main()
