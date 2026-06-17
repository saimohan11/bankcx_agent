from utils.helpers import (
    generate_complaint_id,
    generate_audit_id,
    current_timestamp
)

from utils.logger import get_logger

logger = get_logger("BankCX")

print(generate_complaint_id())

print(generate_audit_id())

print(current_timestamp())

logger.info("Logger Working")