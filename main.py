import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`


messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

'''client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)'''

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)


def main():
    generate_content(client, messages)

def generate_content(client, messages):
    response = client.chat.completions.create(
        model="gemma4:12b",
        messages=messages,
        tools=available_functions,
    )
    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print("Response:")
    print(response.choices[0].message.content)
    message = response.choices[0].message
    for tool_call in message.tool_calls:
        function_args: dict = json.loads(tool_call.function.arguments or "{}")
        result_message = call_function(tool_call, args.verbose)
        try:
            if len(result_message) == 0:
                raise Exception("result_message is empty")
            else:
                if args.verbose == True:
                    print(f"-> {result_message['content']}")
        except Exception as e:
            print(e)
    pass


if __name__ == "__main__":
    main()
