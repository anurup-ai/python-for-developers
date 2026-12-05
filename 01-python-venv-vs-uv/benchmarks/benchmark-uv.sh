#!/bin/bash
set -euo pipefail
echo "UV ENVIRONMENT CREATION"
cd uv-demo
rm -rf .venv
uv sync
echo "UV installation completed!"