package agent.control_plane

default allow := false

# Security Invariant 1: Hard-ban catch-all tools that bypass fine-grained checks
banned_tools := {
    "run_sql_query",
    "generic_http_get",
    "exec_shell",
    "wildcard_db_read",
}

deny contains msg if {
    banned_tools[input.tool.name]
    msg := sprintf("banned catch-all tool blocked: %s", [input.tool.name])
}

# Security Invariant 2: Require both human subject (sub) and agent actor (act)
deny contains msg if {
    not input.identity.sub
    msg := "missing originating human identity (sub claim)"
}

deny contains msg if {
    not input.identity.act
    msg := "missing agent workload identity (act claim)"
}

# Security Invariant 3: Prevent cross-tenant reads before backend execution
deny contains msg if {
    input.identity.tenant_id != input.resource.tenant_id
    msg := "cross-tenant access prohibited"
}

# Security Invariant 4: Require step-up human approval on write or destructive actions
deny contains msg if {
    input.tool.effect in {"write", "delete"}
    not input.approval.step_up_verified
    msg := sprintf("step-up human approval required for %s tool: %s", [input.tool.effect, input.tool.name])
}

# App-team allow rule: only permits explicitly scoped tools when zero forbid invariants trigger
allow if {
    count(deny) == 0
    input.tool.name in input.identity.allowed_tools
}
