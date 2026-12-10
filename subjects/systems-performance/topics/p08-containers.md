---
subject: systems-performance
phase: 3
order: 38
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P8 · Containers
> Containers: cgroups v2, CPU throttling, memory limits, the JVM in a pod, noisy neighbours, warm-up

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 38); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know what Kubernetes resource settings do to latency, and what the JVM sees inside a pod.
**Concepts:** cgroups v2, CFS bandwidth control (quota, period, throttling), requests vs limits at runtime, memory limits and OOMKill, page cache in the memory cgroup, JVM container ergonomics (`availableProcessors`, `MaxRAMPercentage`), noisy neighbours, JIT warm-up and readiness, autoscaling lag.
**Exit check:**
1. Why can a pod using 30% of its CPU limit on average still get throttled?
2. Java `OutOfMemoryError` vs `OOMKilled`: what's the difference, and how do you get each?
3. What does the JVM pick for heap size and CPU count in a pod with `limits.memory=1Gi`, `limits.cpu=1500m`?
4. Why do latency spikes follow a rollout, and how do readiness and warm-up fix it?
5. When are CPU limits a bad idea?

## Weak spots

## Wins

## Notes

## Labs
