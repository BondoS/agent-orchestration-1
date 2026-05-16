from worker import WorkerAgent


class ManagerAgent:
    def __init__(self):
        print("[Manager] Initialized. Awaiting user objective.")

    def orchestrate(self, user_goal: str):
        print(f"[Manager] Breaking down objective: '{user_goal}'")

        task_list = [
            {
                "task": (
                    f"Write code to solve: {user_goal}. "
                    "Format your response as:\nWRITE_FILE: output.py\n[your code here]"
                ),
                "persona": "skills/coder.md",
            },
            {
                "task": (
                    "Use READ_FILE: output.py to read the file, then verify it looks correct. "
                    "If it is good, respond with TASK_COMPLETE."
                ),
                "persona": "skills/tester.md",
            },
        ]

        for step_num, step in enumerate(task_list, 1):
            print(f"\n--- [Manager Executing Step {step_num}] ---")
            worker = WorkerAgent(persona_path=step["persona"])
            result = worker.execute_task(task_description=step["task"])
            print(f"[Manager Receipt] Step {step_num} returned: {result}")

        print("\n[Manager] All steps completed successfully.")
