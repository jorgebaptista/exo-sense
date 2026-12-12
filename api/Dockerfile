FROM python:3.11-slim

WORKDIR /app

COPY api/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# The model locates /ml/artifacts relative to the installed source directory.
COPY ml/ /ml/
RUN pip install --no-cache-dir -e /ml

COPY api/ ./
RUN python -c "from main import app; from detection import ExoplanetModel; ExoplanetModel(auto_train=False)"

ENV PORT=8080
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=5s --start-period=30s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:$PORT/healthz', timeout=4)"
CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port \"$PORT\""]
