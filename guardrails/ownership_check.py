class OwnershipCheck:

    @staticmethod
    def verify(
        logged_in_customer_id,
        transaction
    ):

        if transaction is None:
            return False

        return (
            str(
                transaction["sender_customer_id"]
            )
            ==
            str(
                logged_in_customer_id
            )
        )