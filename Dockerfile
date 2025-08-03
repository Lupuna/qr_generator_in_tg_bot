FROM python:3.12-alpine3.20

COPY core /core
WORKDIR /core

COPY requirements.txt /temp/requirements.txt
RUN pip install -r /temp/requirements.txt
CMD ["python", "main.py"]