#!/bin/bash

set -euo pipefail

echo "VENV ENVIRONMENT CREATION"

cd venv-demo

rm -rf .venv

python3 -m venv .venv

echo "Venv environment created!"

.venv/bin/python -m pip install -r requirements.txt

echo "Pip installation completed!"