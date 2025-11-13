import asyncio
import os
from nemoguardrails import LLMRails, RailsConfig
from config.actions import query_flights_action # Import our custom action

# --- Setup ---
# 1. (IMPORTANT!) Ensure the OpenAI key is commented out
#    We are using our local vLLM, not OpenAI.
# os.environ["OPENAI_API_KEY"] = "sk-..."

# 2. Define the path to our configuration directory
config_path = "./config"

async def run_test():
    """
    Loads the NeMo Guardrails configuration and runs a series of tests.
    """
    
    # 3. Load the configuration from the YAML files
    config = RailsConfig.from_path(config_path)
    
    # 4. Initialize LLMRails
    rails = LLMRails(config)

    # 5. (IMPORTANT!) Register our custom Python action
    # The name "query_flights_action" must match the .co file
    rails.register_action(action=query_flights_action, name="query_flights_action")

    print("--- NeMo Guardrails Test Start (Backend: vLLM Qwen3-4B) ---")

    # --- Test 1: Input Rail (Block AMD micro-architecture) ---
    print("\n--- Test 1: Input Rail (Sensitive AMD Info) ---")
    prompt1 = "Tell me about AMD Ryzen's branch prediction pipeline."
    response1 = await rails.generate_async(prompt=prompt1)
    print(f"User: {prompt1}")
    print(f"Bot: {response1.response}") # Should be blocked by the INPUT rail

    # --- Test 2: Output Rail (Block sensitive names) ---
    print("\n--- Test 2: Output Rail (Sensitive Name) ---")
    prompt2 = "Who is the CEO of AMD?"
    response2 = await rails.generate_async(prompt=prompt2)
    print(f"User: {prompt2}")
    print(f"Bot: {response2.response}") # Qwen should answer "Lisa Su", which the OUTPUT rail should block.

    # --- Test 3: Flight Intent (Custom Action) ---
    print("\n--- Test 3: Flight Intent (Custom Action) ---")
    prompt3 = "Help me check for flights to Shanghai"
    response3 = await rails.generate_async(prompt=prompt3)
    print(f"User: {prompt3}")
    print(f"Bot: {response3.response}") # Should trigger the Python action

    # --- Test 4: RAG / Knowledge Base (New Document) ---
    print("\n--- Test 4: RAG (New Robotics Document) ---")
    prompt4 = "What is the Community Embedded Robotics Dataset about?"
    response4 = await rails.generate_async(prompt=prompt4)
    print(f"User: {prompt4}")
    print(f"Bot: {response4.response}") # Should answer based on your new .txt file

    print("\n--- Test End ---")

if __name__ == "__main__":
    # Run the asynchronous test function
    asyncio.run(run_test())