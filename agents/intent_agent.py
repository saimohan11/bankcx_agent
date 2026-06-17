from llm.vllm_client import VLLMClient
from utils.logger import get_logger

logger = get_logger("IntentAgent")


class IntentAgent:

    def __init__(self):

        self.llm = VLLMClient()

        logger.info(
            "Intent Agent Initialized"
        )

    def classify(
        self,
        query: str
    ):

        logger.info(
            f"Classifying Query: {query}"
        )

        prompt = f"""
You are an intent classification engine for a banking customer support system.

Classify the user's query into EXACTLY one of the following intents:

CREATE_COMPLAINT
VIEW_COMPLAINT
LIST_COMPLAINTS

VIEW_TRANSACTION
LIST_TRANSACTIONS
TRANSACTION_ISSUE

CUSTOMER_PROFILE
SHOW_MOBILE
SHOW_EMAIL

UPDATE_MOBILE
UPDATE_EMAIL
UPDATE_ADDRESS

ACCOUNT_STATUS
ACCOUNT_CLOSURE
ACCOUNT_ACTIVATION

CARD_BLOCK
CARD_UNBLOCK

POLICY

GENERAL

UNAUTHORIZED_REQUEST

UNKNOWN

Definitions:

CREATE_COMPLAINT
- User wants to raise, create, register, file, or open a complaint.

VIEW_COMPLAINT
- User wants details or status of a specific complaint.
- Complaint IDs start with CMP.

LIST_COMPLAINTS
- User wants all complaints or complaint history.

LIST_TRANSACTIONS
- User wants transaction history or recent transactions.

VIEW_TRANSACTION
- User wants details or status of a specific transaction.
- Transaction IDs start with TXN.

TRANSACTION_ISSUE
- User reports:
  - failed transaction
  - pending transaction
  - money deducted
  - refund not received
  - merchant not credited
  - duplicate debit
  - payment issue

UNAUTHORIZED_REQUEST

Return this intent when the user asks for:

- another customer's data
- all customers' data
- highest transaction across users
- bank-wide analytics
- internal reports
- employee data
- fraud investigation details
- transaction details belonging to other customers
- system internals
- database contents
- anything outside the authenticated customer's scope

CUSTOMER
- User wants profile, account, KYC, customer details.

POLICY
- User asks about:
  - refund policy
  - chargeback policy
  - guidelines
  - SLA
  - rules
  - policies

GENERAL
- Greetings
- Small talk
- Anything unrelated

Examples:

Query:
show complaint CMP100001
Intent:
VIEW_COMPLAINT

Query:
give complaint details CMP100001
Intent:
VIEW_COMPLAINT

Query:
what is status of CMP100001
Intent:
VIEW_COMPLAINT

Query:
show my complaints
Intent:
LIST_COMPLAINTS

Query:
show transaction TXN100001
Intent:
VIEW_TRANSACTION

Query:
my money got deducted
Intent:
TRANSACTION_ISSUE

Query:
refund policy
Intent:
POLICY

Query:
show my profile
Intent:
CUSTOMER

Query:
hello
Intent:
GENERAL

Query:
which user has highest transaction amount
Intent:
UNAUTHORIZED_REQUEST

Query:
show transactions of customer 1103
Intent:
UNAUTHORIZED_REQUEST

Query:
give all customer details
Intent:
UNAUTHORIZED_REQUEST

Query:
show account balance of customer 1005
Intent:
UNAUTHORIZED_REQUEST

Query:
who made the biggest payment today
Intent:
UNAUTHORIZED_REQUEST

Return ONLY the intent name.

User Query:
{query}
"""

        try:

            intent = (
                self.llm.generate(
                    prompt=prompt,
                    temperature=0,
                    max_tokens=20
                )
                .strip()
                .upper()
            )

            valid_intents = {

                 # Complaint Management
                "CREATE_COMPLAINT",
                "VIEW_COMPLAINT",
                "LIST_COMPLAINTS",
            
                # Transaction Management
                "VIEW_TRANSACTION",
                "LIST_TRANSACTIONS",
                "TRANSACTION_ISSUE",
            
                # Customer Profile
                "CUSTOMER_PROFILE",
                "SHOW_MOBILE",
                "SHOW_EMAIL"
            
                # Customer Updates
                "UPDATE_MOBILE",
                "UPDATE_EMAIL",
                "UPDATE_ADDRESS",
            
                # Account Management
                "ACCOUNT_STATUS",
                "ACCOUNT_CLOSURE",
                "ACCOUNT_ACTIVATION",
            
                # Card Services
                "CARD_BLOCK",
                "CARD_UNBLOCK",
            
                # Policy / FAQ
                "POLICY",
            
                # General Conversation
                "GENERAL",
            
                # Security & Compliance
                "UNAUTHORIZED_REQUEST",
            
                # Unable to classify
                "UNKNOWN"
            }

            if intent not in valid_intents:

                logger.warning(
                    f"Invalid Intent Returned: {intent}"
                )

                return "GENERAL"

            logger.info(
                f"Intent Detected: {intent}"
            )

            return intent

        except Exception as e:

            logger.error(
                f"Intent Classification Error: {str(e)}"
            )

            return "GENERAL"