FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/* && useradd --create-home --uid 10001 fasttrack
COPY . /opt/fasttrack
USER fasttrack
WORKDIR /repo
ENTRYPOINT ["python","/opt/fasttrack/automation.py"]
