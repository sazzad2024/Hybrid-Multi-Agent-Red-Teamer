# H-MART: Hybrid Multi-Agent Red Teamer Dockerfile
FROM python:3.11-slim

# Install system dependencies + Networking tools for Red Teaming
RUN apt-get update --fix-missing && apt-get install -y \
    curl \
    gnupg \
    nmap \
    hydra \
    netcat-traditional \
    && curl -sL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# Install Official MCP Servers
RUN npm install -g @modelcontextprotocol/server-github @modelcontextprotocol/server-gmail

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run the H-MART main script
CMD ["python3", "main.py"]
