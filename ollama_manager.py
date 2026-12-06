
import subprocess


def run_ollama(command):
    try:
        result = subprocess.run(
            ["ollama", command],
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )
        return result.stdout

    except FileNotFoundError:
        return "Ollama is not installed."

    except subprocess.TimeoutExpired:
        return "Ollama request timed out."

    except subprocess.CalledProcessError as error:
        return f"Ollama error: {error.stderr}"


def installed_models():
    return run_ollama("list")


def running_models():
    return run_ollama("ps")


if __name__ == "__main__":
    print("Installed models:")
    print(installed_models())

    print("Currently running models:")
    print(running_models())
