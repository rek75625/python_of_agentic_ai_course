import ast
import json
import operator
from collections.abc import Callable
from typing import Any

# Import load_dotenv to read environment variables (like OPENAI_API_KEY) from a local .env file.
from dotenv import load_dotenv
from openai import APIError, OpenAI

# Load environment variables from the .env file into os.environ before initializing clients.
load_dotenv()
# Instantiate the OpenAI client, which automatically reads OPENAI_API_KEY from the environment.
client = OpenAI()

DEFAULT_MODEL = "gpt-6-luna"

WEATHER_DATA: dict[str, dict[str, Any]] = {
    "tokyo": {"city": "Tokyo", "temp": 18, "condition": "Rainy", "humidity": 85},
    "london": {"city": "London", "temp": 12, "condition": "Cloudy", "humidity": 70},
    "new york": {"city": "New York", "temp": 25, "condition": "Sunny", "humidity": 45},
}
# Define a whitelist mapping safe AST binary operator types to their corresponding Python math functions.
SAFE_BINARY_OPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
# Define a whitelist mapping safe AST unary operator types to their corresponding Python functions.
SAFE_UNARY_OPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    # Map unary plus (+x) AST nodes to operator.pos.
    ast.UAdd: operator.pos,
    # Map unary negation (-x) AST nodes to operator.neg.
    ast.USub: operator.neg,
}


def _eval_ast_node(node: ast.AST) -> float:
    """
    Recursively evaluate a validated AST node representing an arithmetic expression.
    Args:
        node (ast.AST): An Abstract Syntax Tree node parsed in 'eval' mode.
    Returns:
        float: The computed numerical result of the AST subtree.
    Raises:
        ValueError: If an unsupported AST node type or operator is encountered.
    """
    # Check if the current node is a numeric constant (int or float) in Python 3.8+.
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        # Return the numeric value directly as a float/int.
        return node.value
    # Check if the current node is a binary operation (e.g., left + right).
    if isinstance(node, ast.BinOp) and type(node.op) in SAFE_BINARY_OPS:
        # Recursively evaluate the left-hand operand subtree.
        left_val = _eval_ast_node(node.left)
        # Recursively evaluate the right-hand operand subtree.
        right_val = _eval_ast_node(node.right)
        # Apply the whitelisted binary operator function to both evaluated operands.
        return SAFE_BINARY_OPS[type(node.op)](left_val, right_val)
    # Check if the current node is a unary operation (e.g., -5 or +3).
    if isinstance(node, ast.UnaryOp) and type(node.op) in SAFE_UNARY_OPS:
        # Recursively evaluate the single operand subtree and apply the unary operator.
        return SAFE_UNARY_OPS[type(node.op)](_eval_ast_node(node.operand))
    # Raise a ValueError if any disallowed syntax (function calls, variables, attributes) is detected.
    raise ValueError(f"Unsupported expression element: {type(node).__name__}")


def get_weather(city: str) -> str:
    """
    Retrieve simulated weather information for a given city in JSON format.
    Args:
        city (str): Name of the city to query (case-insensitive, whitespace-trimmed).
    Returns:
        str: A JSON string containing city name, temperature, condition, and humidity.
    """
    # Normalize the input city string by stripping outer whitespace and converting to lowercase.
    normalized_city = city.strip().lower()
    # Look up the normalized city in WEATHER_DATA, falling back to a default unknown record if missing.
    record = WEATHER_DATA.get(
        normalized_city,
        {"city": city.strip(), "temp": 20, "condition": "Unknown", "humidity": 50},
    )
    # Serialize the resulting weather dictionary to a JSON string for the LLM tool response.
    return json.dumps(record)


def calculate(expression: str) -> str:
    """
    Safely parse and evaluate a mathematical expression without using Python's eval().
    Args:
        expression (str): A string containing a mathematical expression (e.g., '2 + 3 * (4 - 1)').
    Returns:
        str: A JSON string containing either the computed 'result' or an 'error' message.
    """
    try:
        # Parse the raw string into an Abstract Syntax Tree in single-expression ('eval') mode.
        tree = ast.parse(expression.strip(), mode="eval")
        # Evaluate the root expression body using our whitelisted recursive AST evaluator.
        result = _eval_ast_node(tree.body)
        # Return the original expression and computed numeric result serialized as JSON.
        return json.dumps({"expression": expression, "result": result})
    except ZeroDivisionError:
        # Catch division-by-zero errors explicitly and return a clear JSON error payload.
        return json.dumps({"error": "Division by zero is not allowed."})
    except (SyntaxError, ValueError, TypeError) as exc:
        # Catch invalid syntax or disallowed operations and return the error message as JSON.
        return json.dumps({"error": f"Invalid expression: {exc}"})


# Map tool names exposed to the LLM to their corresponding local Python callable functions.
AVAILABLE_TOOLS: dict[str, Callable[..., str]] = {
    # Register the 'get_weather' tool name to the get_weather function.
    "get_weather": get_weather,
    # Register the 'calculate' tool name to the calculate function.
    "calculate": calculate,
}
# Define OpenAI-compatible JSON schemas describing each tool's purpose and expected arguments.
TOOL_SCHEMAS: list[dict[str, Any]] = [
    {
        # Specify that this tool definition represents a callable function.
        "type": "function",
        "function": {
            # Name must match the key in AVAILABLE_TOOLS exactly.
            "name": "get_weather",
            # Clear description helping the LLM decide when to invoke this tool.
            "description": "Get the current weather for a city",
            "parameters": {
                # Define the parameters payload as a JSON object.
                "type": "object",
                "properties": {
                    # Describe the 'city' string parameter expected by get_weather().
                    "city": {
                        "type": "string",
                        "description": "The city name (e.g., Tokyo, London)",
                    }
                },
                # Enforce that 'city' must always be provided by the model.
                "required": ["city"],
            },
        },
    },
    {
        # Specify that this tool definition represents a callable function.
        "type": "function",
        "function": {
            # Name must match the key in AVAILABLE_TOOLS exactly.
            "name": "calculate",
            # Clear description helping the LLM decide when to invoke this tool.
            "description": "Evaluate a mathematical expression safely",
            "parameters": {
                # Define the parameters payload as a JSON object.
                "type": "object",
                "properties": {
                    # Describe the 'expression' string parameter expected by calculate().
                    "expression": {
                        "type": "string",
                        "description": "The math expression (e.g., '2 + 2', '100 * 0.15')",
                    }
                },
                # Enforce that 'expression' must always be provided by the model.
                "required": ["expression"],
            },
        },
    },
]
# Define the system prompt instructing the model on ReACT-style step-by-step tool usage.
SYSTEM_PROMPT = (
    "You are a helpful assistant with access to tools. "
    "Think step by step about what the user needs. "
    "Use tools when you need external data or calculations. "
    "When you have enough information, respond directly."
)


def execute_tool_call(tool_call: Any) -> str:
    """
    Parse arguments and safely invoke a requested tool from AVAILABLE_TOOLS.
    Args:
        tool_call (Any): A ChatCompletionMessageToolCall object returned by the OpenAI API.
    Returns:
        str: A JSON-formatted string representing the tool's output or error details.
    """
    # Extract the function name requested by the LLM.
    func_name = tool_call.function.name
    # Look up the matching Python callable in the AVAILABLE_TOOLS registry.
    tool_fn = AVAILABLE_TOOLS.get(func_name)
    # If the model hallucinated an unregistered tool name, return an error JSON payload.
    if tool_fn is None:
        return json.dumps({"error": f"Unknown tool: {func_name}"})
    try:
        # Deserialize the JSON arguments string generated by the LLM into a Python dictionary.
        func_args = json.loads(tool_call.function.arguments or "{}")
        # Log the exact function name and parsed keyword arguments to the console.
        print(f"Tool call: {func_name}({func_args})")
        # Invoke the target tool function using keyword argument unpacking (**func_args).
        return tool_fn(**func_args)
    except (json.JSONDecodeError, TypeError) as exc:
        # Handle malformed JSON or mismatched function signature arguments gracefully.
        return json.dumps({"error": f"Invalid arguments for {func_name}: {exc}"})


def run_agent(user_input: str, max_steps: int = 5, model: str = DEFAULT_MODEL) -> str:
    """
    Python Agentic AI — Refactored ReACT Agent Page 4 of 6
        Execute a bounded ReACT-style agent loop until a final answer or step limit is reached.
        Args:
            user_input (str): The prompt or question submitted by the user.
            max_steps (int): Maximum number of LLM reasoning/tool-calling iterations allowed.
            model (str): The OpenAI model identifier to query.
        Returns:
            str: The final text response produced by the agent.
    """
    # Initialize the conversation history with the system instructions and the user's message.
    messages: list[dict[str, Any] | Any] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ]
    # Loop up to `max_steps` times to prevent infinite tool-calling cycles.
    for step in range(1, max_steps + 1):
        # Print a visual step separator to trace the agent's reasoning progress.
        print(f"\n--- Step {step} ---")
        try:
            # Send the current message history and tool schemas to the OpenAI Chat Completions API.
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                tools=TOOL_SCHEMAS,
            )
        except APIError as exc:
            # Catch API-level errors (e.g., invalid model name, rate limit, network failure).
            error_msg = f"OpenAI API error: {exc}"
            # Display the error in the console and abort the current agent run cleanly.
            print(error_msg)
            return error_msg
        # Extract the assistant's response message object from the first completion choice.
        message = response.choices[0].message
        # Append the assistant's message (including any tool_calls metadata) to conversation history.
        messages.append(message)
        # Check if the assistant chose to respond directly without requesting any tool calls.
        if not message.tool_calls:
            # Default to an empty string if message.content is None.
            final_answer = message.content or ""
            # Print and return the final answer, exiting the ReACT loop.
            print(f"Agent: {final_answer}")
            return final_answer
        # Iterate over every tool call requested by the assistant in this step.
        for tool_call in message.tool_calls:
            # Execute the requested tool and capture its JSON-formatted output.
            result = execute_tool_call(tool_call)
            # Log the tool's return value to the console for observability.
            print(f"Result: {result}")
            # Append a 'tool' role message linked by tool_call.id so the LLM sees the result.
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                }
            )
    # Inform the user if the loop exhausted `max_steps` without producing a final response.
    timeout_msg = "Agent reached maximum steps without completing the task."
    # Print and return the timeout fallback message.
    print(timeout_msg)
    return timeout_msg


def main() -> None:
    """
        Launch an interactive command-line loop to converse with the ReACT AI agent.
    Python Agentic AI — Refactored ReACT Agent Page 5 of 6
    """
    # Display startup instructions to the user in the terminal.
    print("AI Agent Started. Type 'exit' or 'quit' to stop.\n")
    # Continuously prompt for user input until an exit command or keyboard interrupt occurs.
    while True:
        try:
            # Read a line of input from standard input and strip leading/trailing whitespace.
            user_input = input("You: ").strip()
        except KeyboardInterrupt, EOFError:
            # Gracefully handle Ctrl+C or EOF signals without printing a traceback.
            print("\nGoodbye!")
            break
        # Skip empty submissions so unnecessary API calls are not triggered.
        if not user_input:
            continue
        # Check if the user entered a termination keyword (case-insensitive).
        if user_input.lower() in {"exit", "quit"}:
            # Print farewell message and exit the CLI loop.
            print("Goodbye!")
            break
        # Invoke the agent loop for the user's query.
        run_agent(user_input)
        # Print a blank line to visually separate conversation turns.
        print()


# Ensure main() runs only when this script is executed directly, not when imported as a module.
if __name__ == "__main__":
    main()
