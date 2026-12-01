# ==============================================================================
# File 3: Asynchronous Python with async / await (async_await.py)
# ==============================================================================
# Synchronous code runs line-by-line and blocks (waits idle) during slow I/O tasks
# like LLM API calls, database queries, or web requests.
#
# Asynchronous code ('async' and 'await') lets Python pause a waiting task and run
# other tasks concurrently on a single thread using an Event Loop.

import asyncio
import time


# ==============================================================================
# 1. Defining and Running a Basic Coroutine (async def + asyncio.run)
# ==============================================================================
# Calling an 'async def' function returns a coroutine object; it must be awaited
# or executed with asyncio.run().

async def say_hello_async(name: str) -> str:
  await asyncio.sleep(0.5)  # Non-blocking pause (simulates an API call)
  return f"Hello, {name}! (from async coroutine)"

# Run the top-level coroutine using asyncio.run()
greeting = asyncio.run(say_hello_async("Zain"))
print(greeting)


# ==============================================================================
# 2. Sequential vs. Concurrent Execution (asyncio.gather)
# ==============================================================================
# Simulating multiple LLM/API tool calls running concurrently instead of one-by-one.

async def fetch_agent_response(agent_name: str, delay: float) -> str:
  print(f"[{agent_name}] Starting request...")
  await asyncio.sleep(delay)
  print(f"[{agent_name}] Finished in {delay}s")
  return f"{agent_name} result"

async def run_concurrent_agents():
  start_time = time.perf_counter()

  # asyncio.gather() schedules all coroutines concurrently and waits for all to finish:
  results = await asyncio.gather(
    fetch_agent_response("SearchAgent", 1.0),
    fetch_agent_response("SummaryAgent", 1.0),
    fetch_agent_response("FactCheckAgent", 1.0)
  )

  elapsed = time.perf_counter() - start_time
  print("\nAll agent results:", results)
  print(f"Total time taken: {elapsed:.2f}s (instead of 3.00s sequentially!)")

print("\n--- Running Concurrent Tasks ---")
asyncio.run(run_concurrent_agents())


# ==============================================================================
# 3. Creating Background Tasks (asyncio.create_task)
# ==============================================================================
# create_task() schedules a coroutine to start running immediately in the background
# while the current function continues doing other work.

async def background_logger():
  for i in range(1, 4):
    await asyncio.sleep(0.3)
    print(f"  [Background Log] Heartbeat #{i}")

async def main_workflow():
  task = asyncio.create_task(background_logger())
  print("\nMain workflow doing other work...")
  await asyncio.sleep(1.0)
  await task  # Ensure background task finishes before exiting
  print("Main workflow complete.")

asyncio.run(main_workflow())


# ==============================================================================
# 4. Handling Timeouts & Errors in Async Code (asyncio.wait_for)
# ==============================================================================
async def slow_api_call():
  await asyncio.sleep(3.0)
  return "Slow response"

async def fetch_with_timeout():
  try:
    result = await asyncio.wait_for(slow_api_call(), timeout=0.5)
    print(result)
  except asyncio.TimeoutError:
    print("\nCaught TimeoutError: API call took longer than 0.5 seconds!")

asyncio.run(fetch_with_timeout())


# ==============================================================================
# 5. Async Generators (Streaming Tokens Like an LLM Response)
# ==============================================================================
async def stream_tokens(text: str):
  for word in text.split():
    await asyncio.sleep(0.15)
    yield word

async def consume_stream():
  print("\nStreaming response: ", end="")
  async for token in stream_tokens("Agentic AI streams responses word by word!"):
    print(token, end=" ", flush=True)
  print()

asyncio.run(consume_stream())
