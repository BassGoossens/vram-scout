# VRAM Scout

A lightweight, open-source GPU memory checking utility for developers running local AI workloads.

## Features

- NVIDIA GPU detection
- Real-time VRAM availability
- Multiple GPU support
- Configurable memory requirements
- No external Python dependencies

## Usage

Run:

`python vram_scout.py --required 12`

The utility reports whether your GPU currently has sufficient available memory for the requested workload.

## Motivation

VRAM Scout was inspired by challenges encountered while developing Toney, an AI-powered creative production studio that integrates local language models, transcription and automated video processing.

The goal is to help developers avoid unnecessary GPU memory allocation failures.

## Roadmap

- Ollama model detection
- GPU task scheduling
- Model memory estimation
- Automatic hardware benchmarking
- Cross-platform GPU support

## License

MIT

## Author

Bas Goossens
