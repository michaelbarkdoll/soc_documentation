FROM python:3.12.12-slim-bookworm@sha256:593bd06efe90efa80dc4eee3948be7c0fde4134606dd40d8dd8dbcade98e669c AS base
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp
COPY --chmod=0444 stack/bootstrap.py ./
ENTRYPOINT ["python", "-B", "bootstrap.py"]

FROM base AS proxy
RUN python -m pip install --disable-pip-version-check --no-cache-dir --timeout 180 'litellm[proxy]==1.113.3'
COPY --chmod=0444 stack/proxy.yaml ./
USER 10001:10001
CMD ["proxy"]

FROM base AS client
COPY --chmod=0444 lab.py operations.py gateway.py web.py ./
COPY 02-client/data.json ./02-client/
RUN chmod 0555 /app/02-client && chmod 0444 /app/02-client/data.json
USER 10001:10001
RUN python -B -c "import operations; assert operations.fixture('02')['answer'] == 'BLOCK'"
CMD ["client"]
