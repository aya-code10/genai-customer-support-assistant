from model import (
    llama_response,
    granite_response,
    mistral_response
)

models = {
    "Llama": llama_response,
    "Granite": granite_response,
    "Mistral": mistral_response
}

system_prompt = "You are a helpful customer support assistant."
user_prompt = "My order has not arrived yet."

for name, generate in models.items():
    print(f"\nTesting {name}...")

    try:
        result = generate(system_prompt, user_prompt)
        print(result)

    except Exception as e:
        print(f"Error: {e}")