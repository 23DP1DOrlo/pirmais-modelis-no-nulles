FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /darbs

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY dati/ dati/
COPY 01_tirisana.py 02_modelis.py ./

CMD ["sh", "-c", "python 01_tirisana.py && python 02_modelis.py"]
