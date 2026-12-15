FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip check \
    && useradd --system --uid 10001 --create-home plc

COPY --chown=plc:plc plc_sim.py /app/plc_sim.py

USER 10001:10001
EXPOSE 5020
CMD ["python", "plc_sim.py"]
