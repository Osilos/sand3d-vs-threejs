FROM --platform=linux/amd64 python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends git libgl1 libegl1 libxrender1 libx11-6 libxi6 \
      libxkbcommon0 libsm6 libice6 libxxf86vm1 libgomp1 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir 'bpy==5.2.5' \
      'sand3d @ git+https://github.com/Sandflow-ai/sand3d.git@v1.7.0' numpy trimesh
RUN pip install --no-cache-dir \
      'sandflow-evals @ git+https://github.com/Sandflow-ai/sandflow-evals.git@ea1026ba4719eed0ca8de2e74800acacad2feef3'
RUN useradd -m runner
USER runner
WORKDIR /work
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
USER root
RUN apt-get update && apt-get install -y --no-install-recommends libxfixes3 libxrandr2 libxcursor1 libxinerama1 libxext6 \
      libxkbcommon-x11-0 libxcb1 libx11-xcb1 libwayland-client0 libwayland-cursor0 libwayland-egl1 libdbus-1-3 \
      libglu1-mesa libegl-mesa0 libgles2 && rm -rf /var/lib/apt/lists/*
USER runner
