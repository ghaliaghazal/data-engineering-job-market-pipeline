FROM python:3.13-slim

WORKDIR /app

COPY . .

RUN pip install uv

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen

EXPOSE 8501

CMD ["uv", "run", "streamlit", "run", "streamlit_app/app.py", "--server.address=0.0.0.0"]