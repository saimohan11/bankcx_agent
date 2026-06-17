import pandas as pd

from config.settings import CUSTOMERS_CSV
from utils.logger import get_logger

logger = get_logger("CustomerTool")


class CustomerTool:

    def __init__(self):

        self.df = pd.read_csv(
            CUSTOMERS_CSV
        )
        self.df["customer_id"] = (
        self.df["customer_id"]
        .astype(str)
        .str.strip()
    )

    def get_customer(self, customer_id):
    
        print("INPUT CUSTOMER ID:", customer_id)
        print("INPUT TYPE:", type(customer_id))
    
        print(
            self.df["customer_id"].head().tolist()
        )
    
        customer = self.df[
            self.df["customer_id"] == customer_id
        ]
    
        print("MATCH COUNT:", len(customer))
    
        if customer.empty:
            logger.warning(
                f"Customer not found: {customer_id}"
            )
            return None
    
        return customer.iloc[0].to_dict()

    def get_customer_by_mobile(
        self,
        mobile
    ):

        customer = self.df[
            self.df["mobile"].astype(str)
            == str(mobile)
        ]

        if customer.empty:
            return None

        return customer.iloc[0].to_dict()

    def get_customer_by_email(
        self,
        email
    ):

        customer = self.df[
            self.df["email"] == email
        ]

        if customer.empty:
            return None

        return customer.iloc[0].to_dict()