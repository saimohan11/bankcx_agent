from agents.intent_agent import IntentAgent
from agents.next_best_action_agent import NextBestActionAgent
from agents.resolution_agent import ResolutionAgent
from agents.summary_agent import SummaryAgent
from agents.general_agent import GeneralAgent

from tools.customer_tool import CustomerTool
from tools.transaction_tool import TransactionTool
from tools.complaint_tool import ComplaintTool
from memory.chat_memory import ChatMemory
from tools.rag_tool import RAGTool

from guardrails.prompt_injection import (
    PromptInjectionGuard
)

from guardrails.pii_masking import (
    PIIMasking
)

from guardrails.ownership_check import (
    OwnershipCheck
)

from utils.logger import get_logger

import re

logger = get_logger("BankCX")


class BankCXAgent:

    def __init__(self):
        self.memory = ChatMemory()
        self.intent_agent = IntentAgent()
        self.nba_agent = NextBestActionAgent()
        self.resolution_agent = ResolutionAgent()
        self.summary_agent = SummaryAgent()
        self.general_agent = GeneralAgent()

        self.customer_tool = CustomerTool()
        self.transaction_tool = TransactionTool()
        self.complaint_tool = ComplaintTool()

        self.rag_tool = RAGTool()

        self.prompt_guard = PromptInjectionGuard()

        self.pii_guard = PIIMasking()

        self.ownership_guard = OwnershipCheck()

        logger.info(
            "BankCX Agent Initialized"
        )

    def requires_transaction_id(
    self,
    query):

        query = query.lower()
    
        issue_keywords = [
            "failed",
            "pending",
            "money deducted",
            "merchant not received",
            "merchant didn't receive",
            "refund not received",
            "double debit",
            "charged twice",
            "reversal",
            "chargeback",
            "transaction issue",
            "payment issue"
        ]

        return any(
            keyword in query
            for keyword in issue_keywords
        )

    def extract_txn_id(
        self,
        query
    ):

        match = re.search(
            r"(TXN\d+)",
            query.upper()
        )

        if match:
            return match.group(1)

        return None
    def extract_complaint_id(
        self,
        query
    ):

        match = re.search(
            r"(CMP\d+)",
            query.upper()
        )

        if match:
            return match.group(1)

        return None
        
    def reply(
        self,
        customer_id,
        response
    ):
    
        self.memory.add_message(
            customer_id,
            "assistant",
            response
        )
    
        return response

    def process(
        self,
        customer_id,
        query
    ):
        history = self.memory.get_history(customer_id)
        self.memory.add_message(customer_id,"user",query)
        if not self.prompt_guard.is_safe(
            query
        ):
            return (
                "Request blocked by security policy."
            )
        if query.lower() in [
            "what is its status?",
            "its status",
            "show status",
            "details"
        ]:
        
            txn_id = self.memory.get_last_transaction(
                customer_id
            )
        
            if txn_id:
                query = f"show transaction {txn_id}"
                
        intent = self.intent_agent.classify(
            query
        )
    
        customer = (
            self.customer_tool
            .get_customer(
                customer_id
            )
        )
    
        if not customer:
            return "Customer not found."
    
        # =====================================
        # LIST TRANSACTIONS
        # =====================================
    
        if intent == "LIST_TRANSACTIONS":
    
            transactions = (
                self.transaction_tool
                .get_customer_transactions(
                    customer_id
                )
            )
    
            if not transactions:
                return "No transactions found."
    
            response = []
    
            for txn in transactions[:10]:
    
                response.append(
                    f"{txn['txn_id']} | "
                    f"{txn['status']} | "
                    f"₹{txn['amount']} | "
                    f"{txn['receiver_id']}"
                )
    
            return "\n".join(response)
    
        # =====================================
        # VIEW TRANSACTION
        # =====================================
    
        elif intent == "VIEW_TRANSACTION":
    
            txn_id = self.extract_txn_id(query)

            if not txn_id:
            
                txn_id = (
                    self.memory
                    .get_last_transaction(
                        customer_id
                    )
                )
    
            if not txn_id:
                return (
                    "Please provide a valid transaction ID."
                )
    
            transaction = (
                self.transaction_tool
                .get_transaction(
                    txn_id,
                    customer_id
                )
            )
    
            if not transaction:
                return (
                    f"Transaction {txn_id} not found."
                )
    
            if not self.ownership_guard.verify(
                customer_id,
                transaction
            ):
                return (
                    "Unauthorized access. "
                    "This transaction does not belong "
                    "to the authenticated customer."
                )
    
            self.memory.add_message(
                customer_id,
                "assistant",
                transaction["txn_id"]
            )
            
            return (
                f"Transaction ID: {transaction['txn_id']}\n"
                f"Status: {transaction['status']}\n"
                f"Amount: ₹{transaction['amount']}\n"
                f"Channel: {transaction['payment_channel']}\n"
                f"Receiver: {transaction['receiver_id']}\n"
                f"Timestamp: {transaction['txn_timestamp']}"
            )
    
        # =====================================
        # TRANSACTION ISSUE
        # =====================================
    
        elif intent == "TRANSACTION_ISSUE":
    
            txn_id = self.extract_txn_id(
                query
            )
    
            if not txn_id:
    
                return (
                    "I can help investigate this issue.\n\n"
                    "Please provide the transaction ID "
                    "(Example: TXN100001)."
                )
    
            transaction = (
                self.transaction_tool
                .get_transaction(
                    txn_id,
                    customer_id
                )
            )
    
            if not transaction:
                return (
                    f"Transaction {txn_id} not found."
                )
    
            if not self.ownership_guard.verify(
                customer_id,
                transaction
            ):
                return (
                    "Unauthorized access. "
                    "This transaction does not belong "
                    "to the authenticated customer."
                )
    
            policy = (
                self.rag_tool
                .search(
                    query
                )
            )
    
            nba = (
                self.nba_agent
                .recommend(
                    transaction,
                    {},
                    policy
                )
            )
    
            resolution = (
                self.resolution_agent
                .resolve(
                    transaction,
                    {},
                    nba,
                    policy
                )
            )
    
            return (
                self.summary_agent
                .summarize(
                    customer,
                    transaction,
                    {},
                    nba,
                    resolution,
                    policy
                )
            )
    
        # =====================================
        # CREATE COMPLAINT
        # =====================================
    
        elif intent == "CREATE_COMPLAINT":
    
            txn_id = self.extract_txn_id(
                query
            )
    
            if not txn_id:
                return (
                    "Please provide a valid transaction ID."
                )
    
            transaction = (
                self.transaction_tool
                .get_transaction(
                    txn_id
                )
            )
    
            if not transaction:
                return (
                    f"Transaction {txn_id} not found."
                )
    
            if not self.ownership_guard.verify(
                customer_id,
                transaction
            ):
                return (
                    "Unauthorized access. "
                    "You cannot raise a complaint "
                    "for another customer's transaction."
                )
    
            complaint_id = (
                self.complaint_tool
                .create_complaint(
                    customer_id=customer_id,
                    txn_id=txn_id,
                    category="PENDING_TRANSACTION"
                )
            )
    
            complaint = self.complaint_tool.get_complaint(
                complaint_id
            )
            
            self.memory.add_message(
                customer_id,
                "assistant",
                complaint_id
            )
            
            return self.summary_agent.summarize(
                customer,
                transaction,
                complaint,
                "Complaint routed to PAYMENTS team",
                "Expected resolution within 3 business days",
                ""
            )
        # =====================================
        # LIST COMPLAINTS
        # =====================================
    
        elif intent == "LIST_COMPLAINTS":
    
            complaints = (
                self.complaint_tool
                .get_customer_complaints(
                    customer_id
                )
            )
    
            if not complaints:
                return "No complaints found."
    
            response = []
    
            for complaint in complaints:
    
                response.append(
                    f"{complaint['complaint_id']} | "
                    f"{complaint['status']} | "
                    f"{complaint['category']}"
                )
    
            return "\n".join(response)
    
        # =====================================
        # VIEW COMPLAINT
        # =====================================
    
        elif intent == "VIEW_COMPLAINT":
        
            complaint_id = self.extract_complaint_id(
                query
            )
            
            if not complaint_id:
                complaint_id = self.memory.get_last_complaint(
                    customer_id
                )
        
            if not complaint_id:
                return (
                    "Please provide a valid "
                    "complaint ID."
                )
        
            complaint = (
                self.complaint_tool
                .get_complaint(
                    complaint_id
                )
            )
        
            if not complaint:
                return (
                    f"Complaint {complaint_id} "
                    f"not found."
                )
        
            if str(
                complaint["customer_id"]
            ) != str(customer_id):
        
                return (
                    "Unauthorized access. "
                    "This complaint does not "
                    "belong to the authenticated "
                    "customer."
                )
        
            self.memory.add_message(
                customer_id,
                "assistant",
                complaint["complaint_id"]
            )
            
            return self.summary_agent.summarize(
                customer,
                {},
                complaint,
                "",
                "",
                ""
            )
        # =====================================
        # POLICY
        # =====================================
    
        elif intent == "POLICY":
            policy_summary = (self.rag_tool.search(query))
            return (
            f"Policy Summary:\n\n"
            f"{policy_summary}"
        )
        # =====================================
        # CUSTOMER
        # =====================================
    
        elif intent == "CUSTOMER":
    
            customer["mobile"] = (
                self.pii_guard.mask_mobile(
                    str(
                        customer["mobile"]
                    )
                )
            )
    
            customer["email"] = (
                self.pii_guard.mask_email(
                    customer["email"]
                )
            )
    
            return (
                f"Customer ID: {customer['customer_id']}\n"
                f"Name: {customer['customer_name']}\n"
                f"Mobile: {customer['mobile']}\n"
                f"Email: {customer['email']}\n"
                f"City: {customer['city']}\n"
                f"Account Status: {customer['account_status']}"
            )

        elif intent == "UNAUTHORIZED_REQUEST":

            return (
                "Unauthorized request. "
                "You can only access information "
                "related to your own account, "
                "transactions, and complaints."
            )

        elif intent == "UNKNOWN":

            return (
               "I couldn't determine what action you're requesting."
                "Could you rephrase your request?"
            )
            
        elif intent == "SHOW_EMAIL":

            return (
                "Registered Email: "
                + self.pii_guard.mask_email(
                    customer["email"]
                )
            )   

        elif intent == "SHOW_MOBILE":

            return (
                "Registered Mobile: "
                + self.pii_guard.mask_mobile(
                    str(customer["mobile"])
                )
            )

        elif intent == "CUSTOMER_PROFILE":
    
            customer["mobile"] = (
                self.pii_guard.mask_mobile(
                    str(
                        customer["mobile"]
                    )
                )
            )
    
            customer["email"] = (
                self.pii_guard.mask_email(
                    customer["email"]
                )
            )
    
            return (
                f"Customer ID: {customer['customer_id']}\n"
                f"Name: {customer['customer_name']}\n"
                f"Mobile: {customer['mobile']}\n"
                f"Email: {customer['email']}\n"
                f"City: {customer['city']}\n"
                f"Account Status: {customer['account_status']}"
            )
    
        # =====================================
        # GENERAL
        # =====================================
    
        return self.general_agent.respond(query)