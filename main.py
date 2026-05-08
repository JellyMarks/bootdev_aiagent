import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError ("No environmental variable!!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = client.models.generate_content(
            model = "gemini-2.5-flash", 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
                ),
            )
        usage = response.usage_metadata
        if usage is None:
            raise RuntimeError ("Failed API request!!")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}\nPrompt tokens: {usage.prompt_token_count}\nResponse tokens: {usage.candidates_token_count}")

        candids = response.candidates

        if candids:
            for candid in candids:
                messages.append(candid.content)
        response_func = response.function_calls
        if response_func:
            function_results = []
            for func in response_func:
                function_call_result = call_function(func, args.verbose)
                if not function_call_result.parts:
                    raise Exception
                if not function_call_result.parts[0].function_response:
                    raise Exception
                if not function_call_result.parts[0].function_response.response:
                    raise Exception
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                #print(f"Calling function: {func.name}({func.args})")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return
    
    sys.exit("Agent failed to produce a final response")


if __name__ == "__main__":
    main()

