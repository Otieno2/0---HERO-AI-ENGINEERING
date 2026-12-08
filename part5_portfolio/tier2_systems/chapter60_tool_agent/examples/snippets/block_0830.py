result = self.registry.execute(tool_name, arguments)

if isinstance(result, ApprovalRequest):
    return AgentResult(
        status="approval_required",
        answer="The agent paused before a file-changing action.",
        steps=step,
        approval=result,
        audit_hash=chain,
    )
