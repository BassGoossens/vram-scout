
import subprocess
import time


def monitor(interval=2):
    command = [
        "nvidia-smi",
        "--query-gpu=name,temperature.gpu,utilization.gpu,memory.used,memory.total",
        "--format=csv,noheader,nounits"
    ]

    try:
        while True:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
                timeout=10
            )

            for line in result.stdout.strip().splitlines():
                name, temp, load, used, total = [
                    value.strip() for value in line.split(",")
                ]

                print(
                    f"{name} | "
                    f"Temp: {temp} C | "
                    f"Load: {load}% | "
                    f"VRAM: {used}/{total} MiB"
                )

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

    except (OSError, subprocess.SubprocessError):
        print("Unable to retrieve GPU statistics.")


if __name__ == "__main__":
    monitor()
