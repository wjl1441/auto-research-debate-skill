from core.llm import llm

class ProAgent:
    def __init__(self, memory):
        self.memory = memory

    def act(self, topic, round_id):
        context = self.memory.get_context()

        prompt = f"""
You are a researcher arguing FOR the topic.

Topic: {topic}
Round: {round_id}

Debate history:
{context}

Give strong supporting arguments and rebut previous criticisms.
"""

        result = llm.generate(prompt)
        self.memory.add("PRO", result)
        return result


class ConAgent:
    def __init__(self, memory):
        self.memory = memory

    def act(self, topic, round_id):
        context = self.memory.get_context()

        prompt = f"""
You are a critical researcher arguing AGAINST the topic.

Topic: {topic}
Round: {round_id}

Debate history:
{context}

Criticize weaknesses and rebut previous arguments.
"""

        result = llm.generate(prompt)
        self.memory.add("CON", result)
        return result


class JudgeAgent:
    def __init__(self, memory):
        self.memory = memory

    def act(self, topic):
        context = self.memory.get_context()

        prompt = f"""
You are a senior researcher.

Given the full debate:

{context}

Provide:
1. Key insights
2. Strengths vs weaknesses
3. Future research directions
"""

        result = llm.generate(prompt)
        self.memory.add("JUDGE", result)
        return result