FROM node:22-slim
WORKDIR /app
RUN npm init -y >/dev/null && npm install --no-audit --no-fund three@0.187.0 && sed -i 's/"main"/"type": "module",\n  "main"/' package.json
COPY build.mjs /app/build.mjs
USER node
WORKDIR /work
