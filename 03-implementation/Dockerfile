FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app

RUN pip install --no-cache-dir "pymodbus==2.5.3" \
    && useradd --system --uid 10001 --create-home plc
COPY --chown=plc:plc plc_sim.py /app/plc_sim.py

USER 10001:10001
EXPOSE 5020
CMD ["python", "plc_sim.py"]
