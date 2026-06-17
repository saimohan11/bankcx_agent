from rag.retriever import PolicyRetriever


class RAGTool:

    def __init__(self):

        self.retriever = PolicyRetriever()

    def _extract_summary(
        self,
        document
    ):

        if not document:
            return "No matching policy found."

        lines = [
            line.strip()
            for line in document.splitlines()
            if line.strip()
        ]

        title = None

        summary_points = []

        # Extract title

        for line in lines:

            if "POLICY TITLE" in line:

                title = (
                    line.replace(
                        "POLICY TITLE:",
                        ""
                    )
                    .strip()
                )

                break

        # Extract useful bullets

        capture = False

        for line in lines:

            if (
                "POLICY RULES" in line
                or "PURPOSE" in line
            ):
                capture = True
                continue

            if capture:

                if (
                    "SCOPE" in line
                    or "CUSTOMER COMMUNICATION" in line
                    or "AGENT ACTIONS" in line
                ):
                    break

                if (
                    line.startswith("-")
                    or line.startswith("•")
                ):
                    summary_points.append(
                        line
                    )

                elif (
                    len(line) > 20
                    and len(summary_points) < 5
                ):
                    summary_points.append(
                        f"• {line}"
                    )

            if len(summary_points) >= 4:
                break

        response = ""

        if title:

            response += (
                f"{title} Summary\n\n"
            )

        if summary_points:

            response += "\n".join(
                summary_points[:4]
            )

        else:

            response += (
                "Policy found but summary "
                "could not be generated."
            )

        return response

    def get_policy_context(
        self,
        query,
        top_k=1
    ):

        results = self.retriever.retrieve(
            query=query,
            top_k=top_k
        )

        documents = results.get(
            "documents",
            []
        )

        if not documents:
            return (
                "No matching policy found."
            )

        # Chroma returns nested lists
        if (
            isinstance(documents, list)
            and len(documents) > 0
            and isinstance(
                documents[0],
                list
            )
        ):
            documents = documents[0]

        if not documents:
            return (
                "No matching policy found."
            )

        document = documents[0]

        return self._extract_summary(
            document
        )

    def search(
        self,
        query,
        top_k=1
    ):

        return self.get_policy_context(
            query=query,
            top_k=top_k
        )