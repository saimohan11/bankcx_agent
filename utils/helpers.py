import uuid
import random

from datetime import datetime


def generate_complaint_id():
    return f"CMP{random.randint(100000,999999)}"

def generate_audit_id():
    return f"AUD{random.randint(100000,999999)}"


def current_timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )