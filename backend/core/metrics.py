# app/core/metrics.py
from prometheus_client import Counter, Histogram

RETRIEVAL_SECONDS = Histogram(
    "rag_retrieval_duration_seconds", "Vector search latency",
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1, 2.5),
)
LLM_SECONDS = Histogram(
    "rag_llm_duration_seconds", "LLM call latency", ["model"],
    buckets=(0.5, 1, 2, 5, 10, 20, 30, 60),
)
LLM_TOKENS = Counter("rag_llm_tokens_total", "Tokens used", ["model", "type"])
LLM_ERRORS = Counter("rag_llm_errors_total", "LLM call failures", ["model"])

# Auth metrics
AUTH_REQUESTS_TOTAL = Counter(
    "auth_requests_total",
    "Total auth requests by endpoint and status",
    ["endpoint", "status"],
)
AUTH_LATENCY_SECONDS = Histogram(
    "auth_duration_seconds",
    "Latency of auth requests in seconds",
    ["endpoint"],
    buckets=(0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5),
)