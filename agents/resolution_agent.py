from llm.vllm_client import VLLMClient
from llm.prompts import RESOLUTION_PROMPT

from utils.logger import get_logger

logger = get_logger("ResolutionAgent")


class ResolutionAgent:

    def __init__(self):

        self.llm = VLLMClient()

        logger.info(
            "ResolutionAgent Initialized"
        )

    def resolve(
        self,
        transaction,
        complaint,
        nba_result,
        policy_context
    ):

        prompt = RESOLUTION_PROMPT.format(
            transaction=transaction,
            complaint=complaint,
            nba=nba_result,
            policy=policy_context
        )

        response = self.llm.generate(
            prompt=prompt,
            temperature=0
        )

        logger.info(
            "Resolution Generated"
        )

        return self._parse_response(
            response
        )

    def _parse_response(
        self,
        response
    ):

        result = {
            "resolution_status": "",
            "assigned_team": "",
            "complaint_status": "",
            "customer_message": ""
        }

        try:

            lines = response.split("\n")

            for line in lines:

                line = line.strip()

                if line.startswith(
                    "RESOLUTION_STATUS:"
                ):
                    result[
                        "resolution_status"
                    ] = (
                        line.replace(
                            "RESOLUTION_STATUS:",
                            ""
                        ).strip()
                    )

                elif line.startswith(
                    "ASSIGNED_TEAM:"
                ):
                    result[
                        "assigned_team"
                    ] = (
                        line.replace(
                            "ASSIGNED_TEAM:",
                            ""
                        ).strip()
                    )

                elif line.startswith(
                    "COMPLAINT_STATUS:"
                ):
                    result[
                        "complaint_status"
                    ] = (
                        line.replace(
                            "COMPLAINT_STATUS:",
                            ""
                        ).strip()
                    )

                elif line.startswith(
                    "CUSTOMER_MESSAGE:"
                ):
                    result[
                        "customer_message"
                    ] = (
                        line.replace(
                            "CUSTOMER_MESSAGE:",
                            ""
                        ).strip()
                    )

        except Exception as e:

            logger.error(
                f"Resolution Parse Error: {e}"
            )

        return result