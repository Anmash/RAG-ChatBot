from app.services.chat_service import ChatService
from app.services.observability_service import ObservabilityService

service = ChatService()
observability = ObservabilityService()
question = "Which company has APIGateway service?"
result = service.chat_for_evaluation(question)

print("\nQuestion:")
print(result["answer"])

print("\nAnswer:")
print(result["answer"])

print("\nRetrieved context:")
print(result["context"])

print("\nSources:")
print(result["sources"])

print("\nLocal end-to-end latency:")
print(f'{result["latency_ms"]} ms')

# Query LangSmith separately, for evaluation/debugging
try:
    metrics = observability.get_trace_metrics(result["trace_id"])
    print("\nLangSmith metrics:")
    print(metrics)
except Exception as exc:
    print(f"\nCould not fetch LangSmith metrics: {exc}")
