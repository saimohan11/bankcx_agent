from collections import defaultdict
import re


class ChatMemory:

    def __init__(self):

        self.memory = {}

        self.context = defaultdict(dict)

    # =====================================
    # CHAT HISTORY
    # =====================================

    def add_message(
        self,
        customer_id,
        role,
        content
    ):

        customer_id = str(customer_id)

        if customer_id not in self.memory:

            self.memory[customer_id] = []

        self.memory[customer_id].append(
            {
                "role": role,
                "content": content
            }
        )

        # Keep last 20 messages

        self.memory[customer_id] = (
            self.memory[customer_id][-20:]
        )

    def get_history(
        self,
        customer_id
    ):

        customer_id = str(customer_id)

        return self.memory.get(
            customer_id,
            []
        )

    # =====================================
    # CONTEXT MEMORY
    # =====================================

    def set_context(
        self,
        customer_id,
        key,
        value
    ):

        customer_id = str(customer_id)

        self.context[customer_id][key] = value

    def get_context(
        self,
        customer_id,
        key,
        default=None
    ):

        customer_id = str(customer_id)

        return (
            self.context
            .get(customer_id, {})
            .get(key, default)
        )

    # =====================================
    # LAST INTENT
    # =====================================

    def set_last_intent(
        self,
        customer_id,
        intent
    ):

        self.set_context(
            customer_id,
            "last_intent",
            intent
        )

    def get_last_intent(
        self,
        customer_id
    ):

        return self.get_context(
            customer_id,
            "last_intent"
        )

    # =====================================
    # LAST TRANSACTION
    # =====================================

    def set_last_transaction(
        self,
        customer_id,
        transaction
    ):

        self.set_context(
            customer_id,
            "last_transaction",
            transaction
        )

    def get_last_transaction_object(
        self,
        customer_id
    ):

        return self.get_context(
            customer_id,
            "last_transaction"
        )

    def get_last_transaction(
        self,
        customer_id
    ):

        txn = self.get_last_transaction_object(
            customer_id
        )

        if txn:

            return txn.get(
                "txn_id"
            )

        history = self.get_history(
            customer_id
        )

        for msg in reversed(history):

            match = re.search(
                r"(TXN\d+)",
                msg["content"].upper()
            )

            if match:

                return match.group(1)

        return None

    # =====================================
    # LAST COMPLAINT
    # =====================================

    def set_last_complaint(
        self,
        customer_id,
        complaint
    ):

        self.set_context(
            customer_id,
            "last_complaint",
            complaint
        )

    def get_last_complaint_object(
        self,
        customer_id
    ):

        return self.get_context(
            customer_id,
            "last_complaint"
        )

    def get_last_complaint(
        self,
        customer_id
    ):

        complaint = (
            self.get_last_complaint_object(
                customer_id
            )
        )

        if complaint:

            return complaint.get(
                "complaint_id"
            )

        history = self.get_history(
            customer_id
        )

        for msg in reversed(history):

            match = re.search(
                r"(CMP\d+)",
                msg["content"].upper()
            )

            if match:

                return match.group(1)

        return None

    # =====================================
    # LAST CUSTOMER PROFILE
    # =====================================

    def set_customer_profile(
        self,
        customer_id,
        customer
    ):

        self.set_context(
            customer_id,
            "customer_profile",
            customer
        )

    def get_customer_profile(
        self,
        customer_id
    ):

        return self.get_context(
            customer_id,
            "customer_profile"
        )

    # =====================================
    # LAST BOT RESPONSE
    # =====================================

    def set_last_response(
        self,
        customer_id,
        response
    ):

        self.set_context(
            customer_id,
            "last_response",
            response
        )

    def get_last_response(
        self,
        customer_id
    ):

        return self.get_context(
            customer_id,
            "last_response"
        )

    # =====================================
    # CLEAR MEMORY
    # =====================================

    def clear(
        self,
        customer_id=None
    ):

        if customer_id:

            customer_id = str(customer_id)

            self.memory.pop(
                customer_id,
                None
            )

            self.context.pop(
                customer_id,
                None
            )

        else:

            self.memory = {}

            self.context = defaultdict(
                dict
            )