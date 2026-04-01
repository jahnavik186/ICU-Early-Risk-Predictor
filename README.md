# Critical-Care-Risk-API

[![Docker Pulls](https://img.shields.io/docker/pulls/jahnavik186/icu-early-risk-predictor?style=for-the-badge&logo=docker)](https://hub.docker.com/r/jahnavik186/icu-early-risk-predictor)

FastAPI service for predicting ICU patient risk from numeric feature inputs using a pre-trained scikit-learn model.

## Features

- `/predict` endpoint for risk scoring
- `/health` endpoint for container and platform checks
- Docker image hardened for Docker Scout policy improvements
- GitHub Actions workflow prepared to publish attested Docker images

## Local Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Docker Run

```bash
docker build -f dockerfile -t icu-early-risk-predictor .
docker run --rm -p 8000:8000 icu-early-risk-predictor
```

## API

- `GET /`
- `GET /health`
- `POST /predict`

Example request:

```json
{
  "features": [72, 98.6, 120, 80, 18, 95, 1.2, 140]
}
```

## Docker Publishing

The release workflow in `.github/workflows/release.yml` is set up to publish:

- `jahnavik186/icu-early-risk-predictor:latest`
- `jahnavik186/icu-early-risk-predictor:healthfix-v1`

with SBOM and provenance attestations when Docker Hub secrets are configured.
