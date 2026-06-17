import re


class PIIMasking:

    @staticmethod
    def mask_mobile(
        mobile
    ):

        mobile = str(mobile)

        return (
            "XXXXXX"
            +
            mobile[-4:]
        )

    @staticmethod
    def mask_email(
        email
    ):

        if "@" not in email:
            return email

        name, domain = email.split("@")

        return (
            name[:2]
            + "*****@"
            + domain
        )

    @staticmethod
    def mask_text(
        text
    ):

        text = re.sub(
            r"\b\d{10}\b",
            "XXXXXXXXXX",
            text
        )

        return text

