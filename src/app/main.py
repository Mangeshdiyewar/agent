import argparse
import dspy
import litellm
from src.app.graph import create_graph

def main():
    parser = argparse.ArgumentParser(description="An agentic IDE.")
    parser.add_argument("request", type=str, help="The user's request.")
    args = parser.parse_args()

    # --- DSPy setup ---
    # NOTE: This assumes you have Ollama running with the llama3.2 model.
    # You can install Ollama from https://ollama.ai/
    # And run `ollama run llama3.2` to get the model.
    try:
        lm = dspy.LM("ollama_chat/llama3.2", api_base="http://127.0.0.1:11434", api_key="")
        dspy.configure(lm=lm)
    except Exception as e:
        print("Could not connect to Ollama. Please make sure Ollama is running and the llama3.2 model is available.")
        print(f"Error: {e}")
        return

    graph = create_graph()

    initial_state = {
        "request": args.request,
        "plan": [],
        "current_step": 0,
        "files": {},
        "errors": [],
    }

    try:
        final_state = graph.invoke(initial_state)
        print("\n--- Final State ---")
        print(final_state)
        print("---")
    except (litellm.exceptions.APIConnectionError, RuntimeError) as e:
        print("\n---")
        print("Could not connect to Ollama. Please make sure Ollama is running and the llama3.2 model is available.")
        print("This is expected if you are not running Ollama locally.")
        print(f"Details: {e}")
        print("---\n")


if __name__ == "__main__":
    main()
