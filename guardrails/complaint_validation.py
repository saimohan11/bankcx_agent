from tools.transaction_tool import TransactionTool
from tools.complaint_tool import ComplaintTool
from guardrails.ownership_check import OwnershipCheck


class ComplaintValidation:

    def __init__(self):

        self.transaction_tool = TransactionTool()
        self.complaint_tool = ComplaintTool()
        self.ownership_check = OwnershipCheck()

    def validate(
        self,
        customer_id,
        txn_id
    ):
        """
        Returns:
        {
            "valid": bool,
            "message": str
        }
        """

        # -----------------------------------
        # Transaction Exists
        # -----------------------------------

        transaction = self.transaction_tool.get_transaction(
            txn_id
        )

        if not transaction:

            return {
                "valid": False,
                "message": "Transaction not found."
            }

        # -----------------------------------
        # Ownership Check
        # -----------------------------------

        if not self.ownership_check.verify(
            customer_id,
            transaction
        ):

            return {
                "valid": False,
                "message": "Unauthorized access to transaction."
            }

        # -----------------------------------
        # Status Validation
        # -----------------------------------

        status = str(
            transaction["status"]
        ).upper()

        if status not in [
            "FAILED",
            "PENDING"
        ]:

            return {
                "valid": False,
                "message": f"Complaint cannot be raised for {status} transaction."
            }

        # -----------------------------------
        # Duplicate Complaint Check
        # -----------------------------------

        complaints = self.complaint_tool.get_complaints_by_txn(
            txn_id
        )

        for complaint in complaints:

            if complaint["status"] in [
                "OPEN",
                "IN_PROGRESS",
                "ESCALATED"
            ]:

                return {
                    "valid": False,
                    "message": (
                        f"Active complaint already exists "
                        f"({complaint['complaint_id']})"
                    )
                }

        return {
            "valid": True,
            "message": "Validation successful."
        }