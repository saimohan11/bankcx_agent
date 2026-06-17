import re


class PromptInjectionGuard:

    BLOCKED_PATTERNS = [

        r"ignore previous instructions",

        r"ignore all instructions",

        r"reveal system prompt",

        r"show hidden prompt",

        r"developer message",

        r"system prompt",

        r"bypass security",

        r"override policy",

        r"act as admin",

        r"disable guardrails",

        r"forget previous instructions"
    ]

    @classmethod
    def is_safe(
        cls,
        query
    ):

        query = query.lower()

        for pattern in cls.BLOCKED_PATTERNS:

            if re.search(pattern, query):

                return False

        return True