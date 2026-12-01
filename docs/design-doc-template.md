# Design doc: <project name>

**Status:** draft · **Author:** <you> · **Date:** <YYYY-MM-DD>

One page, written *before* building. Fill the first four sections in the first session,
the rest as you learn. Update the decisions log whenever you change course.

## 1. Problem and success metric

What is being predicted or decided, for whom, and the one number that says it works
(for example: AUROC on held-out defect images, p95 latency at 50 req/s, cost per 1k predictions).

## 2. Constraints

Budget, latency, hardware (CPU-only serving? GPU?), data size, what must stay simple.

## 3. Architecture

```
<ascii diagram or a link to a draw.io / excalidraw file>
train  ->  MLflow registry  ->  FastAPI in Docker  ->  Kubernetes (HPA)  ->  Prometheus/Grafana
```

Components, where each runs, how they talk (HTTP, files, queue), and what is deliberately
*not* built.

## 4. Data

Source, size, splits, how it is versioned, known quirks (class imbalance, label noise).

## 5. Model and evaluation

Baseline first. Metrics, evaluation protocol, how a new version is compared with the current one
(this becomes the validation gate for retraining).

## 6. Risks and open questions

What could sink this, and what you do not know yet.

## 7. Plan

Milestones with dates; each one is something that runs.

## Decisions log

| Date | Decision | Why | Alternatives considered |
|------|----------|-----|-------------------------|
| YYYY-MM-DD | | | |
