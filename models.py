
MODELS = {
    "llama3.2:3b": 3,
    "llama3.1:8b": 6,
    "gemma2:9b": 7,
    "qwen3:14b": 12,
    "deepseek-r1:14b": 12,
    "qwen3:32b": 24,
    "llama3.3:70b": 48,
}


def compatible_models(available_vram):
    print("\nAI Model Compatibility")
    print("-" * 40)

    for model, required in MODELS.items():
        status = "READY" if available_vram >= required else "LOW VRAM"

        print(f"{model:<22} {required:>3} GiB  {status}")


if __name__ == "__main__":
    available = float(input("Available VRAM in GiB: "))
    compatible_models(available)
