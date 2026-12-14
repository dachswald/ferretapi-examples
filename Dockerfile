FROM python:3.12-slim
WORKDIR /app
COPY mcp_stdio.py /app/mcp_stdio.py
ENTRYPOINT ["python", "-u", "/app/mcp_stdio.py"]
