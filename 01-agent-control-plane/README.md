# 01: Enterprise AI Agent Control Plane Kit

Reusable architecture artifacts accompanying the canonical technical essay:
**[Everyone Spent 2026 Shipping AI Agents. December Proved Nobody Built the Control Plane.](https://jjmugroup.com/perspectives/enterprise-ai-agent-control-plane)**

> Read the full architectural breakdown (covering centralized policy management vs. distributed enforcement, three hybrid-enterprise operational traps, and primary-source references) on [jjmugroup.com](https://jjmugroup.com/perspectives/enterprise-ai-agent-control-plane). This repository contains only the runnable policies, checklists, and tests.

## Contents & Direct Downloads

| File | Purpose | Direct Raw Link |
| :--- | :--- | :--- |
| `30-day-control-plane-rollout-checklist.csv` | 16 pass/fail milestones across Weeks 1-4 plus Day-90 distributed enforcement transition | [Download CSV](https://raw.githubusercontent.com/asimasiddiqui/enterprise-ai-production-kit/main/01-agent-control-plane/30-day-control-plane-rollout-checklist.csv) |
| `policy-ownership-raci-matrix.csv` | Three-way Platform / App Team / Security governance split to prevent ticket bottlenecks | [Download CSV](https://raw.githubusercontent.com/asimasiddiqui/enterprise-ai-production-kit/main/01-agent-control-plane/policy-ownership-raci-matrix.csv) |
| `envoy-opa-guardrails.rego` | Starter Open Policy Agent (Rego v1) policy bundle enforcing `sub` + `act` identity, tenant isolation, and write step-up checks | [Download Rego](https://raw.githubusercontent.com/asimasiddiqui/enterprise-ai-production-kit/main/01-agent-control-plane/envoy-opa-guardrails.rego) |
| `test_guardrails.py` | Automated `pytest` validation suite for CI verification | [View Tests](./test_guardrails.py) |

## Quickstart

```bash
pip install pytest
pytest -v
```

If you have the OPA CLI installed locally, you can also check Rego syntax directly:

```bash
opa check --strict envoy-opa-guardrails.rego
```

## License

MIT License. See [LICENSE](../LICENSE).
