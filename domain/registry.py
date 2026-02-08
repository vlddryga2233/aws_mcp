from typing import Dict, List, Type
from domain.resource import Resource
from domain.provider import Provider

# Mapping resource type -> provider class
RESOLVERS: Dict[str, Type[Provider]] = {}
# List of provider classes used for inventory collection
COLLECTORS: List[Type[Provider]] = []
# Mapping resource type -> executor class (optional)
EXECUTORS: Dict[str, Type] = {}

PLANNERS: Dict[str, Type] = {}

def register_provider(resource_type: str, resolver: Type[Provider]) -> None:
    RESOLVERS[resource_type] = resolver
    COLLECTORS.append(resolver)


def register_executor(resource_type: str, executor: Type) -> None:
    EXECUTORS[resource_type] = executor

def register_planner(resource_type: str, planner: Type) -> None:
    PLANNERS[resource_type] = planner

def get_planner(resource_type: str):
    """Get a planner instance for the given resource type."""
    if resource_type not in PLANNERS:
        return None
    
    try:
        planner_cls = PLANNERS[resource_type]
        return planner_cls()
    except Exception as e:
        raise ValueError(f"Failed to instantiate planner for '{resource_type}': {str(e)}")

def get_executor(resource_type: str, session):
    if resource_type not in EXECUTORS:
        return f"Error: No executor registered for resource type '{resource_type}'"

    try:
        executor_cls = EXECUTORS[resource_type]
        return executor_cls(session)
    except Exception as e:
        return f"Error: Failed to instantiate executor for '{resource_type}': {str(e)}"


def resolve(ref: Resource, session) -> Resource| str:
    if ref.type not in RESOLVERS:
        return f"Error: No resolver registered for resource type '{ref.type}'"
    
    try:
        resolver_cls = RESOLVERS[ref.type]
        resolver = resolver_cls(session)
        result = resolver.get(ref.name)
        return result
    except ValueError as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: Failed to resolve {ref.type} '{ref.name}': {str(e)}"


def collect_all(session) -> List[Resource]:
    resources: List[Resource] = []
    for c in COLLECTORS:
        resources.extend(c(session).list())
    return resources