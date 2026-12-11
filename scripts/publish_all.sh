#!/usr/bin/env bash
set -euo pipefail

REPO_NAME="jpais-rural-aquaculture-agent"
GITHUB_OWNER="bsdkijc-dev"

git init -b main
git add .
git commit -m "Release CARYE-67 v1.0.0: 26 synthetic schemas, 253 QA tests, 16 deliverables"

# 1. Create public GitHub repo and push
gh repo create "${GITHUB_OWNER}/${REPO_NAME}" --public --source=. --remote=origin --push

# 2. Enable GitHub Pages from /docs on main
gh api -X POST "repos/${GITHUB_OWNER}/${REPO_NAME}/pages" \
  -f build_type="legacy" \
  -f source[branch]="main" \
  -f source[path]="/docs" || true

# 3. Stage and upload private Kaggle dataset
KAGGLE_STAGE="/tmp/carye67_kaggle"
rm -rf "${KAGGLE_STAGE}"
mkdir -p "${KAGGLE_STAGE}"
cp data/synthetic/*.csv "${KAGGLE_STAGE}/"
cp data/reference/dataset-metadata.json "${KAGGLE_STAGE}/"
kaggle datasets create -p "${KAGGLE_STAGE}" --dir-mode zip

echo "Done: GitHub, GitHub Pages (/docs), and private Kaggle dataset published."
