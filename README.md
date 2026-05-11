# Cloud Network Diagnostics (CLI)

Small **read-only** Python CLI for AWS VPC inventory: lists VPCs and optional route table summaries. Demonstrates **boto3**, **pytest**, and **GitHub Actions**—aligned with cloud networking and automation roles.

## Features

- `cnd vpc list` — table of VPC IDs, CIDRs, default flag, DNS settings
- `cnd routes summarize --vpc-id <id>` — route tables in a VPC with main association flag

No writes to your account; uses standard EC2 describe APIs.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

Configure AWS credentials (profile or environment) as usual for boto3.

## Usage

```bash
cnd vpc list
cnd routes summarize --vpc-id vpc-0123456789abcdef0
```

## Tests

Tests use **moto** to mock AWS; no real account required.

```bash
pytest -q
```

## LinkedIn / resume angle

- Python automation for cloud networking visibility
- CI with lint + tests on every push
