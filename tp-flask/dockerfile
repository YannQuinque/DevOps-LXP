FROM ubuntu:latest

RUN apt-get update && apt-get install -y python3 python3-pip

RUN pip3 install --break-system-packages flask

WORKDIR /home/user

COPY app.py .

CMD ["python3", "app.py"]