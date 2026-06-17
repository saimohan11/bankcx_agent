from llm.vllm_client import VLLMClient
from llm.prompts import NEXT_BEST_ACTION_PROMPT

from utils.logger import get_logger

logger = get_logger("NextBestActionAgent")


class NextBestActionAgent:

    def __init__(self):

        self.llm = VLLMClient()

        logger.info(
            "NextBestActionAgent Initialized"
        )

    def _parse_response(
        self,
        response
    ):

        result = {
            "issue": "",
            "action": "",
            "priority": "",
            "team": "",
            "escalate": ""
        }

        if not response:
            return result

        for line in response.splitlines():

            line = line.strip()

            if line.startswith("ISSUE:"):

                result["issue"] = (
                    line.replace(
                        "ISSUE:",
                        ""
                    ).strip()
                )

            elif line.startswith("ACTION:"):

                result["action"] = (
                    line.replace(
                        "ACTION:",
                        ""
                    ).strip()
                )

            elif line.startswith("PRIORITY:"):

                result["priority"] = (
                    line.replace(
                        "PRIORITY:",
                        ""
                    ).strip()
                )

            elif line.startswith("TEAM:"):

                result["team"] = (
                    line.replace(
                        "TEAM:",
                        ""
                    ).strip()
                )

            elif line.startswith("ESCALATE:"):

                result["escalate"] = (
                    line.replace(
                        "ESCALATE:",
                        ""
                    ).strip()
                )

        return result

    def recommend(
        self,
        transaction,
        complaint,
        policy_context
    ):

        prompt = NEXT_BEST_ACTION_PROMPT.format(
            transaction=transaction,
            complaint=complaint,
            policy=policy_context
        )

        response = self.llm.generate(
            prompt=prompt,
            temperature=0,
            max_tokens=150
        )

        logger.info(
            "Next Best Action Generated"
        )

        logger.info(
            f"NBA Response: {response[:200]}"
        )

        parsed = self._parse_response(
            response
        )

        return parsed