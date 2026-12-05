
def execute_approved_correction(approval_id, caller):
    approval = get_approval(approval_id)

    # Verify trusted identity and permissions
    if not caller.can_approve_financial_changes:
        raise PermissionError("Not authorized")

    # Only approved requests can proceed
    if approval.status != "APPROVED":
        raise ValueError("Approval required")

    # Execute through controlled backend service
    result = financial_service.apply_correction(
        case_id=approval.case_id,
        amount=approval.amount,
        idempotency_key=approval.id
    )

    record_audit_event(
        approval_id=approval.id,
        actor_id=caller.id,
        action="CORRECTION_EXECUTED",
        outcome=result.status
    )

    return result
