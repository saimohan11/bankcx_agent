import pandas as pd

from config.settings import TRANSACTIONS_CSV
from audit.audit_logger import AuditLogger
from utils.logger import get_logger

logger = get_logger("TransactionTool")


class TransactionTool:

    def __init__(self):

        self.df = pd.read_csv(TRANSACTIONS_CSV)

        self.df["txn_id"] = (
            self.df["txn_id"]
            .astype(str)
            .str.strip()
        )

        self.df["sender_customer_id"] = (
            self.df["sender_customer_id"]
            .astype(str)
            .str.strip()
        )

    def get_transaction(
        self,
        txn_id,
        customer_id=None
    ):

        txn_id = str(txn_id).strip()

        txn = self.df[
            self.df["txn_id"] == txn_id
        ]

        if txn.empty:

            logger.warning(
                f"Transaction not found: {txn_id}"
            )

            return None

        txn_data = txn.iloc[0].to_dict()

        if customer_id:

            AuditLogger.log_action(
                customer_id=customer_id,
                action="VIEW_TRANSACTION",
                target_id=txn_id
            )

        return txn_data

    def get_customer_transactions(
        self,
        customer_id
    ):

        customer_id = str(customer_id).strip()

        txns = self.df[
            self.df["sender_customer_id"]
            == customer_id
        ]

        return txns.to_dict(
            orient="records"
        )

    def get_failed_transactions(
        self,
        customer_id
    ):

        customer_id = str(customer_id).strip()

        txns = self.df[
            (self.df["sender_customer_id"] == customer_id)
            &
            (self.df["status"] == "FAILED")
        ]

        return txns.to_dict(
            orient="records"
        )

    def get_pending_transactions(
        self,
        customer_id
    ):

        customer_id = str(customer_id).strip()

        txns = self.df[
            (self.df["sender_customer_id"] == customer_id)
            &
            (self.df["status"] == "PENDING")
        ]

        return txns.to_dict(
            orient="records"
        )