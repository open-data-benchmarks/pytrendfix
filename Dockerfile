FROM python:3.12-slim
RUN useradd -m -u 1001 appuser
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir .
USER appuser
ENTRYPOINT ["pytrendfix", "mcp"]
