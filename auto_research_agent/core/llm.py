import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

class LLM:
    def generate(self, prompt):
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response["choices"][0]["message"]["content"]

llm = LLM()