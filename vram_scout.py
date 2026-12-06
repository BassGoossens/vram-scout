
import argparse
import subprocess


def get_gpus():
    result = subprocess.run(
        [
            "nvidia-smi",
            "--query-gpu=name,memory.total,memory.used,memory.free",
            "--format=csv,noheader,nounits"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    for line in result.stdout.strip().splitlines():
        name, total, used, free = line.split(", ")

        yield {
            "name": name,
            "total": int(total),
            "used": int(used),
            "free": int(free)
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--required", type=float, default=8)
    args = parser.parse_args()

    try:
        for gpu in get_gpus():
            free = gpu["free"] / 1024

            print(f"\nGPU: {gpu['name']}")
            print(f"Total VRAM: {gpu['total'] / 1024:.2f} GB")
            print(f"Available VRAM: {free:.2f} GB")
            print(f"Required VRAM: {args.required} GB")

            if free >= args.required:
                print("Status: Ready")
            else:
                print("Status: Insufficient VRAM")

    except (FileNotFoundError, subprocess.CalledProcessError):
        print("Could not detect an NVIDIA GPU using nvidia-smi.")


if __name__ == "__main__":
    main()
