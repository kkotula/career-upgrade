# Project ideas
> Projects worth keeping in mind; none is scheduled. One becomes a subject or a lab only through the gate in `AGENTS.md`.

## JVM diagnostics Kubernetes operator (Nov 2026)
A `JvmDiagnostic` custom resource targets pods by label. On demand, or on triggers (OOMKilled,
restart spikes), the operator uses ephemeral containers and `jcmd` to capture thread dumps,
heap histograms or JFR recordings, uploads them to S3/MinIO, and reports in `.status`.
Ties into Go/Kubernetes-operator roles and into JVM diagnostics (`java-concurrency` S11).

Staged plan:
1. MVP: a thread dump into a ConfigMap.
2. Upload to MinIO; status conditions; finalizers.
3. Heap histograms and JFR recordings with a duration (long-running, resumable reconcile).
4. Auto-triggers with rate limiting.
5. Later: webhooks, CRD versioning and conversion, envtest + kind in CI.

First hurdle: `jcmd` attach from an ephemeral container (`targetContainerName`, same UID,
shared `/tmp`).

## Kubernetes chaos-monkey operator in Go (Dec 2026)
A learning lab with kubebuilder on minikube, mentioned in December 2026. Parked with the
Kubernetes side sessions (see `status.md` § Later).
