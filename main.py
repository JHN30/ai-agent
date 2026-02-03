import os, argparse, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function
import time

time.sleep(15)

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Api Key is not found")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Initialize messages with the user's input
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # --- START OF AGENT LOOP ---
    for i in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            )
        )

        if response.usage_metadata is None:
            raise RuntimeError("API response did not include usage metadata.")

        if args.verbose:
            print(f"\n--- Iteration {i+1} ---")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # 1. Add ALL candidates to conversation history
        if not response.candidates:
            print("Error: No candidates returned.")
            sys.exit(1)
            
        for candidate in response.candidates:
            messages.append(candidate.content)

        # 2. Extract function calls from the first candidate
        first_candidate = response.candidates[0]
        function_calls = [
            part.function_call 
            for part in first_candidate.content.parts 
            if part.function_call is not None
        ]

        # 3. Check if we are done
        if not function_calls:
            print(f"\nFinal response:\n{response.text}")
            return # Exit successfully

        # 4. Execute tools and collect results
        function_results_parts = []
        for function_call in function_calls:
            print(f" - Calling function: {function_call.name}")
            
            # Use your existing call_function logic
            function_call_result = call_function(function_call, verbose=args.verbose)

            # Validation checks as per your original code
            if not function_call_result.parts:
                raise RuntimeError("Function call result returned no parts.")
            
            first_part = function_call_result.parts[0]
            if first_part.function_response is None:
                raise RuntimeError("Part does not contain a function_response.")
            
            function_results_parts.append(first_part)

            if args.verbose:
                 print(f" -> {first_part.function_response.response}")

        # 5. Add tool results back to the history as a 'user' role
        messages.append(types.Content(role="user", parts=function_results_parts))

    # If the loop finishes without returning, we hit the limit
    print("\nError: Maximum iterations (20) reached without a final response.")
    sys.exit(1)
    # --- END OF AGENT LOOP ---

if __name__ == "__main__":
    main()