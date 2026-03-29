FROM ubuntu:22.04

RUN apt-get update && apt-get -y install python3 \
    python3-pip

WORKDIR /app

COPY ./requirements.txt ./requirements.txt
# caching is important
RUN pip install --no-cache -r requirements.txt
COPY ./app.py ./app.py

CMD ["python3", "app.py"]