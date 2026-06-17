from llm.vllm_client import VLLMClient

client = VLLMClient()

response = client.generate(
    "Say hello in one sentence."
)

print(response)