from providers.aws.session import get_session
from domain.registry import resolve
from domain.resource import Resource


def get_resource(resource_type: str, name: str, account: str | None = None):
    """
    Get a specific resource by type and name.
    
    Args:
        resource_type: Type of resource (e.g., "storage", "function")
        name: Name/ID of the resource
        account: AWS account (optional)
    
    Returns:
        Resource object if found, or error message string if not found/error
    """
    session = get_session(account)
    ref = Resource(type=resource_type, name=name, account=account)
    result = resolve(ref, session)
    return result
    