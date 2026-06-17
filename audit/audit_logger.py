import pandas as pd

from config.settings import AUDIT_LOG_CSV

from utils.helpers import (
    generate_audit_id,
    current_timestamp
)

from utils.logger import get_logger


logger = get_logger("AuditLogger")


class AuditLogger:

    @staticmethod
    def log_action(
        customer_id,
        action,
        target_id,
        result="SUCCESS"
    ):

        try:

            audit_df = pd.read_csv(
                AUDIT_LOG_CSV
            )

            new_row = {

                "audit_id":
                    generate_audit_id(),

                "timestamp":
                    current_timestamp(),

                "customer_id":
                    customer_id,

                "action":
                    action,

                "target_id":
                    target_id,

                "result":
                    result
            }

            audit_df.loc[
                len(audit_df)
            ] = new_row

            audit_df.to_csv(
                AUDIT_LOG_CSV,
                index=False
            )

            logger.info(
                f"Audit Logged: "
                f"{action} -> {target_id}"
            )

            return True

        except Exception as e:

            logger.error(
                f"Audit Error: {e}"
            )

            return False