# Kubernetes Secure Configuration

A hardened Kubernetes deployment with a default-deny network policy and an automated policy check.

A demonstration project by [Dr. Peter Wainaina](https://github.com/dr-peterwainaina), created in 2026.

## Requirements

Python 3.10 or later

## Run

```bash
pip install -r requirements.txt
python -m pytest
python check.py manifests/app.yaml
```

## Scope

Checks Deployments only. Add allow rules to the network policy for your own traffic.

## Licence

MIT
