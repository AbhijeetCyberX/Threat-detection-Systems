from typing import Any, Dict, List

EVENT_QUEUE: List[Dict[str, Any]] = []

def publish_event(topic: str, payload: Dict[str, Any]) -> None:
    EVENT_QUEUE.append({"topic": topic, "payload": payload})