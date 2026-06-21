import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("No API key was found. Check the .env file.")

client = genai.Client(api_key=api_key)



def main():
    print("Hello from gemini!")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt), types.Part(text=args.user_prompt)])
    ]
    
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages, 
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0)
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
    
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
        if response.function_calls:
            function_result_list = []
            for function in response.function_calls:
                function_call_result = call_function(function, args.verbose)
                if not function_call_result.parts:
                    raise Exception("No parts found")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Nothing found in the first part")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("No response found in the first part")
            
                function_result_list.append(function_call_result.parts[0])
                
            
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            
            messages.append(types.Content(role="user", parts=function_result_list))
        
        else:
            print(response.text)
            break
    else:
        print("Max iteration reached")
        sys.exit(1)
    


if __name__ == "__main__":
    main()
