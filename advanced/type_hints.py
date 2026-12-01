# ==============================================================================
# File 2: Type Hints & Data Validation (type_hints.py)
# ==============================================================================
# Type hints (type annotations) specify expected variable, parameter, and return types.
# Python does not enforce basic type hints at runtime, but IDEs (VS Code) and AI frameworks
# (like OpenAI Agents SDK, LangChain, and PydanticAI) rely heavily on them for
# structured outputs, tool calling, and validation.

from typing import Optional, Union, Any, Callable, TypedDict
from dataclasses import dataclass, field


# ==============================================================================
# 1. Basic Variable & Function Type Annotations
# ==============================================================================
agent_name: str = "ResearchAssistant"
max_retries: int = 3
temperature: float = 0.7
is_streaming: bool = True

def greet_user(name: str, formal: bool = False) -> str:
  if formal:
    return f"Good day, {name}."
  return f"Hey, {name}!"

print(greet_user("Ali"))
print(greet_user("Dr. Sara", formal=True))


# ==============================================================================
# 2. Collection Type Hints (list, dict, tuple, set)
# ==============================================================================
# Python 3.9+ allows built-in collection names directly in type annotations:
tags: list[str] = ["ai", "python", "agents"]
scores: dict[str, float] = {"accuracy": 0.95, "latency": 0.12}
coordinates: tuple[float, float] = (33.6844, 73.0479)
unique_ids: set[int] = {101, 102, 103}

def summarize_scores(results: dict[str, float]) -> float:
  if not results:
    return 0.0
  return round(sum(results.values()) / len(results), 2)

print("\nAverage score:", summarize_scores(scores))


# ==============================================================================
# 3. Optional & Union Types (str | None)
# ==============================================================================
# Use 'str | None' (or Optional[str]) when a value may be a string OR None.
# Use 'int | float' (or Union[int, float]) when multiple types are valid.

def find_user_email(user_id: int) -> str | None:
  users = {1: "ali@example.com", 2: "sara@example.com"}
  return users.get(user_id)

def scale_value(value: int | float, factor: int | float = 2) -> float:
  return float(value * factor)

print("\nFound email:", find_user_email(1))
print("Missing email:", find_user_email(99))
print("Scaled value:", scale_value(15, 1.5))


# ==============================================================================
# 4. TypedDict (Structured Dictionaries with Fixed Keys & Types)
# ==============================================================================
# Useful for defining the exact shape of JSON payloads or API message dictionaries.

class AgentMessage(TypedDict):
  role: str
  content: str
  tokens: int

msg: AgentMessage = {
  "role": "assistant",
  "content": "How can I help you today?",
  "tokens": 8
}
print("\nTypedDict message:", msg["role"], "->", msg["content"])


# ==============================================================================
# 5. @dataclass (Clean Classes Without Boilerplate __init__ / __repr__)
# ==============================================================================
# Automatically generates __init__, __repr__, and __eq__ based on type annotations.

@dataclass
class AgentConfig:
  model_name: str
  temperature: float = 0.5
  max_tokens: int = 1000
  tools: list[str] = field(default_factory=list)

config = AgentConfig(model_name="gpt-4o-mini", tools=["web_search", "calculator"])
print("\nDataclass instance:", config)


# ==============================================================================
# 6. Runtime Data Validation with Pydantic BaseModel (Optional Third-Party)
# ==============================================================================
# Pydantic enforces type hints at RUNTIME and automatically parses/validates JSON data.
# Install via: uv add pydantic   (or: pip install pydantic)

# Uncomment below once 'pydantic' is installed in your virtual environment:
#
# from pydantic import BaseModel, Field, ValidationError
#
# class TaskOutput(BaseModel):
#   task_title: str
#   priority: int = Field(ge=1, le=5)  # Must be between 1 and 5
#   completed: bool = False
#
# valid_task = TaskOutput(task_title="Build AI Agent", priority="4")  # Coerces "4" -> 4
# print("\nPydantic validated model:", valid_task.model_dump())
#
# try:
#   invalid_task = TaskOutput(task_title="Invalid", priority=10)  # Fails validation (> 5)
# except ValidationError as e:
#   print("Pydantic validation error:", e)
