FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server_mcp.py agent_client.py ./

CMD ["python", "agent_client.py"]
