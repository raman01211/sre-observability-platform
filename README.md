# SRE Observability Platform

Full-stack observability implementation for Kubernetes workloads with SLO-driven alerting, distributed tracing, and real-time dashboards.

## Components

- **Metrics**: Prometheus (scrape + recording rules) -> Grafana (dashboards + alerting)
- **Logging**: Fluentd/Logstash -> Elasticsearch -> Kibana (ELK Stack)
- **Tracing**: OpenTelemetry Collector -> Jaeger/Tempo -> Grafana
- **APM**: Dynatrace for application performance monitoring
- **Alerting**: Alertmanager -> PagerDuty with SLO-based alerting rules

## Features

- SLO/SLI definition and error-budget tracking with burn-rate alerting
- Multi-cluster monitoring with Thanos/Prometheus federation
- Automated incident response with runbooks and PagerDuty on-call schedules
- Real-time dashboards for engineering teams and management
- Cost visibility and FinOps dashboards
- Log correlation with traces and metrics for faster root cause analysis

## Architecture

```
Applications -> OpenTelemetry SDK/Agent
                 |-> Prometheus/Grafana (Metrics)
                 |-> ELK Stack (Logs)
                 |-> Jaeger/Tempo (Traces)
                 |-> Dynatrace (APM)

Alertmanager -> PagerDuty -> On-Call Engineer
```

## Tech Stack

| Category | Technology |
|----------|-----------|
| Metrics | Prometheus, Thanos, Grafana |
| Logging | Elasticsearch, Logstash, Kibana (ELK) |
| Tracing | OpenTelemetry, Jaeger, Tempo |
| APM | Dynatrace, Application Insights |
| Alerting | Alertmanager, PagerDuty |
| Kubernetes | AKS/EKS, Helm, Kustomize |

## Quick Install

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add elastic https://helm.elastic.co
helm repo add open-telemetry https://open-telemetry.github.io/opentelemetry-helm-charts
helm upgrade --install kube-prometheus-stack prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace
```

---

*More at [ramansrivastava.dev](https://ramansrivastava.dev) | [github.com/raman01211](https://github.com/raman01211)*
