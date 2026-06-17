from llm.vllm_client import VLLMClient


class GeneralAgent:

    def __init__(self):

        self.llm = VLLMClient()

    def respond(
        self,
        query
    ):

        prompt = f"""
You are BankCX virtual banking assistant.

User: {query}

Respond naturally and professionally.
"""

        return self.llm.generate(
            prompt
        )