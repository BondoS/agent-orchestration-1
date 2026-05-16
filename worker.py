import os
from dotenv import load_dotenv
import openai
from tools import write_local_file, read_local_file

load_dotenv()


class WorkerAgent:
    def __init__(self, persona_path: str):
        with open(persona_path, "r") as f:
            self.system_prompt = f.read()
        self.persona_path = persona_path

        api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
        base_url = "https://openrouter.ai/api/v1" if os.getenv("OPENROUTER_API_KEY") else None

        self.client = openai.OpenAI(api_key=api_key, base_url=base_url)

    def execute_task(self, task_description: str, max_iters: int = 3) -> str:
        context_history = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": f"Your task is: {task_description}"},
        ]

        print(f"\n[Worker] Starting task loop with persona: {self.persona_path}")

        for iteration in range(max_iters):
            print(f"[Worker Loop] Iteration {iteration + 1}/{max_iters}...")

            model = "openai/gpt-4o-mini" if os.getenv("OPENROUTER_API_KEY") else "gpt-4o-mini"
            response = self.client.chat.completions.create(
                model=model,
                messages=context_history,
            )
            ai_text = response.choices[0].message.content
            print(f"[Worker AI Response]: {ai_text[:120]}...")

            if "WRITE_FILE:" in ai_text:
                parts = ai_text.split("WRITE_FILE:")
                filename, content = parts[1].split("\n", 1)
                tool_result = write_local_file(filename.strip(), content)

                context_history.append({"role": "assistant", "content": ai_text})
                context_history.append({"role": "user", "content": f"Tool Result: {tool_result}"})
                continue

            if "READ_FILE:" in ai_text:
                parts = ai_text.split("READ_FILE:")
                filename = parts[1].split("\n", 1)[0].strip()
                tool_result = read_local_file(filename)

                context_history.append({"role": "assistant", "content": ai_text})
                context_history.append({"role": "user", "content": f"Tool Result: {tool_result}"})
                continue

            if "TASK_COMPLETE" in ai_text:
                return ai_text

            context_history.append({"role": "assistant", "content": ai_text})
            context_history.append({"role": "user", "content": "Please proceed or output TASK_COMPLETE."})

        return "Task hit max iterations without explicit completion."
