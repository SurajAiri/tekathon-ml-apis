FROM python:3.12-slim

# Install uv.
# COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy the application into the container.
COPY . /app

# Install the application dependencies.
WORKDIR /app
# RUN uv sync --frozen --no-cache

RUN pip install --no-cache-dir -r requirements.txt

# Run the application.
CMD ["python", "main.py"]