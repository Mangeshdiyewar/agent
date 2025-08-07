# main.py
import dspy
import litellm

class CodeGenerator(dspy.Signature):
    """Generate Python code from a natural language description."""

    description = dspy.InputField(desc="A natural language description of the code to generate.")
    code = dspy.OutputField(desc="The generated Python code.")

def main():
    print("Welcome to the Agentic IDE!")

    # --- DSPy setup ---
    # NOTE: This assumes you have Ollama running with the llama3.2 model.
    # You can install Ollama from https://ollama.ai/
    # And run `ollama run llama3.2` to get the model.
    lm = dspy.LM("ollama_chat/llama3.2", api_base="http://127.0.0.1:11434", api_key="")
    dspy.configure(lm=lm)

    # --- Code generation example ---
    generate_code = dspy.Predict(CodeGenerator)

    description = "a function that takes two numbers and returns their sum"
    try:
        result = generate_code(description=description)
        print(f"Description: {description}")
        print(f"Generated code:\n{result.code}")
    except (litellm.exceptions.APIConnectionError, RuntimeError) as e:
        print("\n---")
        print("Could not connect to Ollama. Please make sure Ollama is running and the llama3.2 model is available.")
        print("This is expected if you are not running Ollama locally.")
        print(f"Details: {e}")
        print("---\n")


if __name__ == "__main__":
    main()
