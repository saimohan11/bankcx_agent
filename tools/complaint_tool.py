import pandas as pd

from config.settings import COMPLAINTS_CSV
from audit.audit_logger import AuditLogger

from utils.helpers import (
    generate_complaint_id,
    current_timestamp
)

from utils.logger import get_logger

logger = get_logger("ComplaintTool")


class ComplaintTool:

    def _load_data(self):

        df = pd.read_csv(COMPLAINTS_CSV)

        df["customer_id"] = (
            df["customer_id"]
            .astype(str)
            .str.strip()
        )

        df["complaint_id"] = (
            df["complaint_id"]
            .astype(str)
            .str.strip()
        )

        return df

    def create_complaint(
        self,
        customer_id,
        txn_id,
        category,
        priority="MEDIUM",
        assigned_team="PAYMENTS"
    ):

        try:

            df = self._load_data()

            complaint_id = generate_complaint_id()

            new_row = {
                "complaint_id": complaint_id,
                "customer_id": str(customer_id),
                "txn_id": txn_id,
                "category": category,
                "status": "OPEN",
                "priority": priority,
                "assigned_team": assigned_team,
                "created_date": current_timestamp(),
                "last_updated": current_timestamp(),
                "resolution_notes": ""
            }

            df.loc[len(df)] = new_row

            df.to_csv(
                COMPLAINTS_CSV,
                index=False
            )

            return complaint_id

        except Exception as e:

            logger.error(
                f"Complaint Creation Error: {str(e)}"
            )

            return None

    def get_complaint(
        self,
        complaint_id
    ):

        complaint_id = str(
            complaint_id
        ).strip()

        df = self._load_data()

        complaint = df[
            df["complaint_id"]
            == complaint_id
        ]

        if complaint.empty:
            return None

        return complaint.iloc[0].to_dict()

    def get_customer_complaints(
        self,
        customer_id
    ):

        customer_id = str(
            customer_id
        ).strip()

        df = self._load_data()

        complaints = df[
            df["customer_id"]
            == customer_id
        ]

        return complaints.to_dict(
            orient="records"
        )