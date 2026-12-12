# Build with API/labs as the context. The image runs the CLI as a non-root user.
FROM python:3.12-slim
WORKDIR /workspace
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY run.py gateway.py ./
COPY shared/dialog.png ./shared/
COPY 12-platform/lab.py 12-platform/test_lab.py ./12-platform/
USER 65534:65534
ENTRYPOINT ["python", "run.py", "12"]
