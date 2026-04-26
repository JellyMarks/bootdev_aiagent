import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    print("Hello, one second please!")


if __name__ == "__main__":
    main()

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
response = client.models.generate_content(
    model = "gemini-2.5-flash", contents=messages
    #contents = [args.user_prompt, client]
    )
usage = response.usage_metadata
if usage is None:
    raise RuntimeError ("Failed API request!!")
if args.verbose:
    print(f"User prompt: {args.user_prompt}\nPrompt tokens: {usage.prompt_token_count}\nResponse tokens: {usage.candidates_token_count}")
print(response.text)