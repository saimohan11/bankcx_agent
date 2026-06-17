from llm.vllm_client import VLLMClient
from llm.prompts import SUMMARY_PROMPT

from utils.logger import get_logger

logger = get_logger("SummaryAgent")


class SummaryAgent:

    def __init__(self):

        self.llm = VLLMClient()

        logger.info(
            "SummaryAgent Initialized"
        )

    def summarize(
        self,
        customer,
        transaction,
        complaint,
        nba,
        resolution,
        policy_context
    ):

        prompt = SUMMARY_PROMPT.format(
            customer=customer,
            transaction=transaction,
            complaint=complaint,
            nba=nba,
            resolution=resolution,
            policy_context=policy_context
        )

        response = self.llm.generate(
            prompt=prompt,
            temperature=0.1
        )

        logger.info(
            "Summary Generated"
        )

        return response