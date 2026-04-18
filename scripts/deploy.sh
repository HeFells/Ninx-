#!/usr/bin/env bash
set -euo pipefail
IMAGE_TAG=${1:-latest}
echo "Building and pushing images with tag ${IMAGE_TAG}"
docker build -t ninx/backend:${IMAGE_TAG} ./backend
docker build -t ninx/frontend:${IMAGE_TAG} ./frontend
docker push ninx/backend:${IMAGE_TAG}
docker push ninx/frontend:${IMAGE_TAG}
