
from providers.aws.session import get_session
from domain.registry import collect_all

def list_resources(account: str | None = None, resource_type: str | None = None):
    """
    List deployed AWS resources.
    
    Args:
        account: AWS account (optional)
        resource_type: Filter by resource type (e.g., "storage", "lambda", None for all)
    
    Returns:
        Formatted string with list of resources
    """
    session = get_session(account)
    resources = collect_all(session)

    output = []

    for r in resources:
        # Filter by resource type if specified
        if isinstance(r, str):
            return f"Error: {r}"
        if resource_type and r.type != resource_type:
            continue

        output.append(f"{r.type.capitalize()}: {r.name}")

    if not output:
        if resource_type:
            return f"No resources found of type '{resource_type}'"
        else:
            return "No resources found"
    
    header = f"Resources of type '{resource_type}'" if resource_type else "All deployed resources"
    return f"{header}:\n" + "\n".join(output)
