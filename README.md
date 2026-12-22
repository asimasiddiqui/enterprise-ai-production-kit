# Enterprise AI Production Kit

Reusable architecture checklists, governance matrices, and starter policies accompanying canonical technical essays on [jjmugroup.com/perspectives](https://jjmugroup.com/perspectives).

## Kits

| Kit | Canonical Essay | Artifacts |
| :--- | :--- | :--- |
| [`01-agent-control-plane`](./01-agent-control-plane) | [Everyone Spent 2026 Shipping AI Agents. December Proved Nobody Built the Control Plane.](https://jjmugroup.com/perspectives/enterprise-ai-agent-control-plane) | 30-day rollout checklist CSV, Policy Ownership RACI CSV, OPA Rego v1 guardrails, `pytest` CI suite |

## Local Verification

    pip install pytest
    pytest -v

## License

MIT License. See [LICENSE](./LICENSE).
