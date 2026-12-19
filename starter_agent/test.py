# <!-- Python notes formatting | Starter agent_basics.py combining uv, Pydantic, async/await, .env secrets, and context managers -->
# ==============================================================================
# Starter Agentic AI Workflow: Combining All 5 Core Concepts (agent_basics.py)
# ==============================================================================
# This script brings together all five modern Python essentials used in Agentic AI:
# 1. uv & Virtual Environments  -> Isolated dependencies (pydantic, python-dotenv, openai-agents, etc.)
# 2. .env & Secrets Management  -> Loading API keys safely without hardcoding them
# 3. Pydantic & Type Hints      -> Enforcing structured inputs & outputs for AI tools/responses
# 4. Context Managers ('with')  -> Managing agent trace/session lifecycle and timing automatically
# 5. Async / Await & Concurrency-> Running multiple agent tool calls concurrently with asyncio.gather()


# ==============================================================================
# STEP 0: Terminal Setup with 'uv' (Run once in your PowerShell terminal)
# ==============================================================================
#   uv init
#   uv add pydantic python-dotenv
#   uv run agent_basics.py
#
# Note: The script below includes clean fallbacks so it runs immediately even before
# you install 'pydantic' or 'python-dotenv', and automatically uses them once installed!

import asyncio
import json
import os
import time
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Literal


# ==============================================================================
# STEP 1: Secrets & .env Loading
# ==============================================================================
# Try loading from a real .env file using python-dotenv if installed;
# otherwise simulate loading an environment configuration safely.
try:
  from dotenv import load_dotenv
  load_dotenv()
except ImportError:
  pass

# For this standalone demo, set a fallback demo key if OPENAI_API_KEY isn't in your .env yet:
os.environ.setdefault("OPENAI_API_KEY", "sk-demo-agentic-ai-key-9876")
os.environ.setdefault("AGENT_MODEL", "gpt-4o-mini")

def load_api_key(env_name: str = "OPENAI_API_KEY") -> str:
  key = os.getenv(env_name)
  if not key:
    raise EnvironmentError(f"Missing required secret: {env_name}. Add it to your .env file.")
  return key

def mask_key(key: str) -> str:
  return "*" * max(0, len(key) - 4) + key[-4:]


# ==============================================================================
# STEP 2: Structured Output Schemas (Pydantic BaseModel with Dataclass Fallback)
# ==============================================================================
# In Agentic AI, agents use schemas to validate tool arguments and guarantee
# that LLM responses match a strict JSON structure.

try:
  from pydantic import BaseModel, Field

  class ResearchFinding(BaseModel):
    topic: str
    summary: str
    confidence: float = Field(ge=0.0, le=1.0)
    sources: list[str] = Field(default_factory=list)

  class FinalAgentReport(BaseModel):
    goal: str
    status: Literal["completed", "partial", "failed"]
    findings: list[ResearchFinding]
    total_tokens_used: int

  USING_PYDANTIC = True

except ImportError:
  # Fallback if 'pydantic' has not been installed with 'uv add pydantic' yet
  @dataclass
  class ResearchFinding:
    topic: str
    summary: str
    confidence: float
    sources: list[str]

    def model_dump_json(self, indent: int = 2) -> str:
      return json.dumps(self.__dict__, indent=indent)

  @dataclass
  class FinalAgentReport:
    goal: str
    status: str
    findings: list[ResearchFinding]
    total_tokens_used: int

    def model_dump_json(self, indent: int = 2) -> str:
      data = {
        "goal": self.goal,
        "status": self.status,
        "findings": [f.__dict__ for f in self.findings],
        "total_tokens_used": self.total_tokens_used,
      }
      return json.dumps(data, indent=indent)

  USING_PYDANTIC = False


# ==============================================================================
# STEP 3: Async Context Manager for Agent Session & Tracing
# ==============================================================================
# Manages setup (API key verification, session start) and teardown (latency logging,
# closing network clients) automatically—even if an agent tool raises an error.

@asynccontextmanager
async def agent_session(agent_name: str):
  api_key = load_api_key("OPENAI_API_KEY")
  model = os.getenv("AGENT_MODEL", "gpt-4o-mini")
  start_time = time.perf_counter()

  print(f"=== Starting Agent Session: '{agent_name}' ===")
  print(f"Model: {model} | Key: {mask_key(api_key)} | Pydantic Active: {USING_PYDANTIC}\n")

  try:
    yield {"agent_name": agent_name, "model": model}
  except Exception as err:
    print(f"\n[Session Error] Agent '{agent_name}' encountered an error: {err}")
    raise
  finally:
    elapsed = time.perf_counter() - start_time
    print(f"\n=== Closed Session: '{agent_name}' (Total Elapsed: {elapsed:.2f}s) ===")


# ==============================================================================
# STEP 4: Asynchronous Agent Tools (Simulated Parallel Tool Calls)
# ==============================================================================
# When an AI agent needs information from multiple tools (e.g., Web Search, Docs,
# Database), running them concurrently with 'asyncio.gather()' cuts latency dramatically.

async def web_search_tool(query: str) -> tuple[ResearchFinding, int]:
  print(f"  [Tool: WebSearch] Querying '{query}'...")
  await asyncio.sleep(0.8)  # Simulates non-blocking network I/O
  finding = ResearchFinding(
    topic="Web Trends",
    summary=f"Latest industry practices for {query} emphasize structured outputs and async tools.",
    confidence=0.92,
    sources=["https://python.org", "https://pypi.org"]
  )
  return finding, 145

async def internal_db_tool(query: str) -> tuple[ResearchFinding, int]:
  print(f"  [Tool: Database] Fetching records for '{query}'...")
  await asyncio.sleep(0.6)  # Simulates non-blocking database query
  finding = ResearchFinding(
    topic="Internal Knowledge Base",
    summary=f"Found 3 internal architecture templates matching '{query}'.",
    confidence=0.98,
    sources=["internal_kb://architecture_v2"]
  )
  return finding, 110

async def code_analyzer_tool(query: str) -> tuple[ResearchFinding, int]:
  print(f"  [Tool: CodeAnalyzer] Scanning repository for '{query}'...")
  await asyncio.sleep(0.7)  # Simulates non-blocking analysis task
  finding = ResearchFinding(
    topic="Codebase Audit",
    summary="All modules follow type hints and isolated virtual environment standards.",
    confidence=0.95,
    sources=["repo://src/agents/"]
  )
  return finding, 130


# ==============================================================================
# STEP 5: Main Agent Orchestrator (Putting Everything Together)
# ==============================================================================

async def run_research_agent(user_goal: str) -> FinalAgentReport:
  async with agent_session("OrchestratorAgent") as session:
    print(f"[{session['agent_name']}] Goal received: '{user_goal}'")
    print(f"[{session['agent_name']}] Dispatching 3 tools concurrently...\n")

    # Execute all 3 async tools in parallel
    tool_outputs = await asyncio.gather(
      web_search_tool(user_goal),
      internal_db_tool(user_goal),
      code_analyzer_tool(user_goal),
    )

    # Unpack validated findings and sum token usage
    findings = [item for item in tool_outputs]
    total_tokens = sum(item for item in tool_outputs)

    # Construct and validate the final structured report
    report = FinalAgentReport(
      goal=user_goal,
      status="completed",
      findings=findings,
      total_tokens_used=total_tokens
    )
    return report


# ==============================================================================
# Entry Point
# ==============================================================================
if __name__ == "__main__":
  final_report = asyncio.run(run_research_agent("Building Production Agentic AI Workflows"))
  print("\n--- Structured Agent Output (JSON) ---")
  print(final_report.model_dump_json(indent=2))
