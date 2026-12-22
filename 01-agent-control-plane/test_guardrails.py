import csv
from pathlib import Path

ROOT = Path(__file__).parent


def test_rollout_checklist_schema_and_completeness():
    path = ROOT / "30-day-control-plane-rollout-checklist.csv"
    assert path.exists(), "Rollout checklist CSV is missing"
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 16, f"Expected 16 rollout milestones, found {len(rows)}"
    phases = {r["Phase"] for r in rows}
    assert phases == {
        "Week 1: Visibility",
        "Week 2: Kill Catch-Alls",
        "Weeks 3-4: Enforce",
    }
    for r in rows:
        assert r["ID"].startswith("CP-")
        assert r["Owner"].strip() != ""
        assert r["Pass_Fail_Exit_Criterion"].strip() != ""
    cp16 = [r for r in rows if r["ID"] == "CP-16"][0]
    assert "distribute enforcement" in cp16["Milestone"].lower()


def test_raci_matrix_has_three_way_ownership():
    path = ROOT / "policy-ownership-raci-matrix.csv"
    assert path.exists(), "Policy ownership RACI CSV is missing"
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) >= 8
    required_cols = {
        "Control_Plane_Layer",
        "Platform_Team",
        "App_Product_Team",
        "Security_Team",
        "Automated_CI_Runtime_Gate",
    }
    assert required_cols.issubset(rows[0].keys())
    forbid_row = [r for r in rows if "Global forbid invariants" in r["Control_Plane_Layer"]]
    assert len(forbid_row) == 1
    assert "Owner" in forbid_row[0]["Security_Team"]
    assert "Cannot override" in forbid_row[0]["App_Product_Team"]


def test_rego_policy_enforces_core_invariants():
    rego = (ROOT / "envoy-opa-guardrails.rego").read_text(encoding="utf-8")
    assert "default allow := false" in rego, "Policy must fail closed by default"
    for banned in ("run_sql_query", "generic_http_get", "exec_shell"):
        assert banned in rego, f"Expected catch-all tool {banned} in banned_tools"
    assert "input.identity.sub" in rego
    assert "input.identity.act" in rego
    assert "input.identity.tenant_id != input.resource.tenant_id" in rego
    assert "step_up_verified" in rego
