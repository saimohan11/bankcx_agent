import re
import requests

from config.settings import (
    CHAT_COMPLETIONS_URL,
    DEFAULT_MODEL
)

from utils.logger import get_logger

logger = get_logger("VLLMClient")


class VLLMClient:

    def __init__(self):

        self.endpoint = CHAT_COMPLETIONS_URL
        self.model = DEFAULT_MODEL

        logger.info(
            f"VLLM Client Initialized | Model={self.model}"
        )

    def _clean_response(
        self,
        text
    ):

        if not text:
            return ""

        # DeepSeek R1 thinking block cleanup

        if "</think>" in text:
            text = text.split("</think>")[-1]

        text = re.sub(
            r"<think>.*?</think>",
            "",
            text,
            flags=re.DOTALL
        )

        text = text.strip()

        return text

    def generate(
        self,
        prompt,
        temperature=0.1,
        max_tokens=512,
        system_prompt=None
    ):

        try:

            messages = []

            if system_prompt:

                messages.append(
                    {
                        "role": "system",
                        "content": system_prompt
                    }
                )

            messages.append(
                {
                    "role": "user",
                    "content": prompt
                }
            )

            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a banking operations assistant. "
                            "Return only the final answer. "
                            "Never show reasoning, thinking process, analysis, chain of thought, or explanations."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0,
                "max_tokens": max_tokens,
                "stop": [
                    "<think>",
                    "</think>"
                ]
            }

            response = requests.post(
                self.endpoint,
                json=payload,
                timeout=120
            )

            response.raise_for_status()

            result = response.json()

            content = (
                result["choices"][0]
                ["message"]
                ["content"]
            )

            content = self._clean_response(
                content
            )

            return content

        except requests.exceptions.Timeout:

            logger.error(
                "LLM Request Timed Out"
            )

            return (
                "Sorry, the request timed out."
            )

        except requests.exceptions.ConnectionError:

            logger.error(
                "Unable to connect to vLLM server"
            )

            return (
                "Sorry, the AI service "
                "is currently unavailable."
            )

        except Exception as e:

            logger.error(
                f"LLM Error: {str(e)}"
            )

            return (
                "Sorry, I am unable "
                "to process your request."
            )

    def health_check(self):

        try:

            response = requests.get(
                self.endpoint.replace(
                    "/chat/completions",
                    "/models"
                ),
                timeout=30
            )

            response.raise_for_status()

            return True

        except Exception:

            return False