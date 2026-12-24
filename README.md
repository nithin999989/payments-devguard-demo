# Payments service · DevGuard CI example

[![Payments CI](https://github.com/nithin999989/payments-devguard-demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nithin999989/payments-devguard-demo/actions/workflows/ci.yml)

This Python service looks up payment status. Its team standardizes on `httpx` so reviewers can focus on payment behavior. The test mocks the HTTP request. No live payment system or credentials are required.

## Compare the two runs

| Branch | Import in [payments.py](src/payments.py) | Expected outcome |
| --- | --- | --- |
| [main](https://github.com/nithin999989/payments-devguard-demo/actions?query=branch%3Amain) | `import httpx as client` | Gate passes and the unit test runs |
| [violation](https://github.com/nithin999989/payments-devguard-demo/actions?query=branch%3Aviolation) | `import requests as client` | DevGuard flags line 2 and GitHub skips the test job |

[Compare the one-line change](https://github.com/nithin999989/payments-devguard-demo/compare/main...violation). Both branches run the same workflow and use the same policy.

## How it works

1. The [CI workflow](.github/workflows/ci.yml) installs the [DevGuard release](https://github.com/nithin999989/devguard/releases/tag/v0.1.0) from a wheel pinned by SHA-256 in [requirements-ci.txt](requirements-ci.txt). No scanner source is copied into this repository.
2. The CLI checks the application against [devguard.yaml](devguard.yaml). The workflow annotates findings on GitHub and returns the original exit code.
3. GitHub runs the payment lookup test only after the policy gate succeeds. Branch protection is a separate repository setting.

## Run locally

Use Python 3.12 in a virtual environment. From the repository root run

```sh
python -m pip install -r requirements-ci.txt -r requirements.txt
devguard check src --config devguard.yaml
python -m unittest discover -s tests -v
```

To reproduce the failure, switch to the `violation` branch and repeat the DevGuard command. Expect `Replace requests with httpx` and exit code 1. The scanner reads source files without importing the disallowed package.
