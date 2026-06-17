from audit.audit_logger import AuditLogger

AuditLogger.log_action(
    customer_id=1001,
    action="VIEW_TRANSACTION",
    target_id="TXN1002"
)

print("Audit Test Completed")