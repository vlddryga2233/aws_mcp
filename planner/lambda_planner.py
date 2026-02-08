from domain.resource import Lambda
from domain.plan import Plan
from typing import Any


class LambdaUpdatePlanner:
    """Planner for Lambda function updates."""
    
    def plan(self, lambda_resource: Lambda, params: dict) -> Plan:
        if lambda_resource.environment == "dev":
            return Plan(
                allowed=True,
                reason="Lambda can be updated in dev environment",
                actions=[{"name": "update", "params": params}],
                requires_approval=False
        )
        elif not lambda_resource.vpc_config or lambda_resource.vpc_config == "public":
            return Plan(
                allowed=True,
                reason="Lambda is not in VPC, lower risk",
                actions=[{"name": "update", "params": params}],
                requires_approval=True
            )
        else:
            return Plan(
                allowed=False,
                reason="Cannot update Lambda in non-dev environment",
                actions=[{"name": "update", "params": params}],
                requires_approval=False
            )


