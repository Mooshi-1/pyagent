import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from google import genai
from google.genai import types
from call_function import available_functions

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("env load failed")

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

resp = client.models.generate_content(
    model='gemini-2.5-flash', 
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

if resp.usage_metadata is not None and args.verbose:
    prompt = resp.usage_metadata.prompt_token_count
    candidate = resp.usage_metadata.candidates_token_count
    print(f"User prompt: {messages}")

    print(f"Prompt tokens: {prompt}")
    print(f"Response tokens: {candidate}")

print("Respones:")
print(resp.text)

if resp.function_calls:
    for func in resp.function_calls:
        print(f"Calling function: {func.name}({func.args})")