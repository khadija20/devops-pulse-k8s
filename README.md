# DevOps Pulse API — End-to-End CI/CD & Kubernetes Deployment

A containerized **FastAPI + Redis** microservice demonstrating an automated DevOps workflow using **Git**, **Docker**, **GitHub Actions**, **GitHub Container Registry (GHCR)**, and **Kubernetes**.

## Architecture

```text
Developer (Git PR) ──► GitHub Actions (CI/CD) ──► GHCR (Docker Image)
                                                         │
                                                         ▼
Client ──► K8s Service (ClusterIP) ──► FastAPI Pods (2 Replicas) ──► Redis Pod