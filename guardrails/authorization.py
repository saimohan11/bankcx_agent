class Authorization:

    ROLE_PERMISSIONS = {

        "CUSTOMER": [
            "VIEW_TRANSACTION",
            "CREATE_COMPLAINT",
            "VIEW_COMPLAINT",
            "VIEW_POLICY"
        ],

        "AGENT": [
            "VIEW_TRANSACTION",
            "CREATE_COMPLAINT",
            "VIEW_COMPLAINT",
            "VIEW_POLICY",
            "ESCALATE_COMPLAINT",
            "CLOSE_COMPLAINT"
        ],

        "ADMIN": [
            "*"
        ]
    }

    @classmethod
    def is_authorized(
        cls,
        role,
        action
    ):

        role = role.upper()

        action = action.upper()

        permissions = cls.ROLE_PERMISSIONS.get(
            role,
            []
        )

        if "*" in permissions:
            return True

        return action in permissions