FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends git build-essential cmake && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir 'sandflow-evals @ git+https://github.com/Sandflow-ai/sandflow-evals.git@ea1026ba4719eed0ca8de2e74800acacad2feef3'
RUN useradd -m runner
USER runner
