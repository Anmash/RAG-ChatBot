import time
from langsmith import Client

class ObservabilityService:
    def __init__(self):
        self.client = Client()

    @staticmethod
    def _seconds(latency):
        if latency is None:
            return None
        if hasattr(latency, "total_seconds"):
            return latency.total_seconds()
        return float(latency)

    def get_trace_metrics(self, trace_id: str) -> dict:
        if not trace_id:
            return {"retrieval_latency_ms": None,"llm_latency_ms": None,"llm_cost_usd": None,}

        runs = []

        # Allow time for LangSmith to finish recording the trace
        for attempt in range(4):
            runs = list(self.client.list_runs(trace_id=trace_id,limit=100,))
            retrieval_runs = [run for run in runs if run.name == "hybrid_retrieval" and run.run_type == "retriever"]
            llm_runs = [run for run in runs if run.run_type == "llm"]
            retrieval_ready = any(
                run.end_time is not None and run.latency is not None
                for run in retrieval_runs
            )
            llm_ready = bool(llm_runs) and all(run.end_time is not None for run in llm_runs)
            if retrieval_ready and llm_ready:
                break
            if attempt < 3:
                time.sleep(1)

        # Debug: verify what LangSmith actually returned
        for run in runs:
            if run.run_type in ("retriever", "llm"):
                print(
                    f"LangSmith run: name={run.name}, "
                    f"type={run.run_type}, "
                    f"latency={run.latency}, "
                    f"end_time={run.end_time}, "
                    f"total_cost={run.total_cost}"
                )

        retrieval_run = next((run for run in retrieval_runs if run.latency is not None),None,)
        retrieval_seconds = (self._seconds(retrieval_run.latency) if retrieval_run else None)
        llm_latencies = [self._seconds(run.latency) for run in llm_runs if run.latency is not None]
        llm_costs = [float(run.total_cost) for run in llm_runs if run.total_cost is not None]

        return {
            "retrieval_latency_ms": (round(retrieval_seconds * 1000, 2) if retrieval_seconds is not None else None),
            "llm_latency_ms": (round(sum(llm_latencies) * 1000, 2) if llm_latencies else None),
            "llm_cost_usd": (round(sum(llm_costs), 8) if llm_costs else None),
        }
