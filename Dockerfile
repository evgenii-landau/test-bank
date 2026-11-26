FROM mcr.microsoft.com/playwright/python:v1.64.1-noble

ARG TEST_PROFILE=api
ARG BACKEND_URL=http://host.docker.internal:4111/api

ENV TEST_PROFILE=${TEST_PROFILE}
ARG DATA_BASE_URL=postgresql+psycopg2://symfony:password@host.docker.internal:5432/symfony_db

ENV BACKEND_URL=${BACKEND_URL}
ENV DATA_BASE_URL=${DATA_BASE_URL}

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["pytest", "-m", "api", "--alluredir=/app/reports/allure"]
