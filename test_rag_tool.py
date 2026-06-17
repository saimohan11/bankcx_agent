# test_rag_tool.py

from tools.rag_tool import RAGTool

rag = RAGTool()

context = rag.get_policy_context(
    "UPI transaction failed because of bank timeout"
)

print(context[:1000])