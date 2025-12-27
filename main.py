import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from google import genai
from google.genai import types
from call_function import available_functions, call_function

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

for i in range(0, 20):
    try:
        resp = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

        if resp.function_calls is None and resp.text is None:
            print(f'loop exiting at iteration {i}')
            break

        if resp.candidates is not None:
            for item in resp.candidates:
                if item.content is not None:
                    messages.append(item.content)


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

                function_call_result = call_function(func, args.verbose)

                if not function_call_result.parts:
                    raise ValueError("call func .parts is empty")
                
                function_response = function_call_result.parts[0].function_response
                if not function_response:
                    raise ValueError("response is empty")
                
                result = function_response.response 
                if not result:
                    raise ValueError("result is empty")
                
                parts_result = function_call_result.parts[0]

                if args.verbose:
                    print(f"-> {result}")

                messages.append(types.Content(parts=[parts_result], role="user"))
        
    except Exception as e:
        print(f'Error: ocurred while iterating generate content: {e}')
        continue