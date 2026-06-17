COMPLAINT_STATUS = [
    "OPEN",
    "IN_PROGRESS",
    "WAITING_CUSTOMER",
    "ESCALATED",
    "RESOLVED",
    "CLOSED"
]

VALID_TRANSITIONS = {

    "OPEN": [
        "IN_PROGRESS",
        "ESCALATED"
    ],

    "IN_PROGRESS": [
        "WAITING_CUSTOMER",
        "RESOLVED"
    ],

    "WAITING_CUSTOMER": [
        "IN_PROGRESS"
    ],

    "ESCALATED": [
        "RESOLVED"
    ],

    "RESOLVED": [
        "CLOSED"
    ],

    "CLOSED": []
}