from providers.aws.session import get_session
from domain.registry import Resource, resolve, get_executor, get_planner
from typing import Any
from domain.plan import Plan


def update_resource(resource_type: str, name: str, account: str | None, params: dict[str, Any], approve: bool = False):
    session = get_session()

    resource_ref = Resource(type=resource_type, name=name, account=account)
    resource_info = resolve(resource_ref, session)

    if isinstance(resource_info, str):
        return {"status": "error", "message": resource_info}

    executor = get_executor(resource_type, session)
    if isinstance(executor, str):
        return {"status": "error", "message": executor}

    # Get the planner for this resource type and generate a plan
    planner = get_planner(resource_type)
    if planner:
        try:
            plan: Plan = planner.plan(resource_info, params)
        except Exception as e:
            return {"status": "error", "message": f"Planning failed: {str(e)}"}
    else:
        # Default plan if no planner registered
        plan = Plan(
            allowed=False,
            requires_approval=False,
            reason="No planner registered; update blocked",
            actions=[{"op": "update", "params": params}]
        )

    if not plan.allowed:
        return {"status": "blocked", "reason": plan.reason}

    if plan.requires_approval and not approve:
        return {
            "status": "approval_required",
            "reason": plan.reason,
            "planned_actions": plan.actions
        }

    # Prefer `update` method, fall back to `apply`
    if hasattr(executor, "update"):
        result = executor.update(name, params)
    elif hasattr(executor, "apply"):
        result = executor.apply(name, params)
    else:
        return {"status": "error", "message": "Executor does not implement update/apply"}

    # Check if executor returned an error
    if isinstance(result, str) and (result.startswith("Error") or "Exception" in result):
        return {"status": "error", "message": result}

    return {"status": "success", "message": f"{name} has been updated", "result": result}