import os
import sys
from pathlib import Path
import tomllib
from mcp.server.fastmcp import FastMCP
import aioboto3

mcp = FastMCP('aws_mcp')

_DEFAULT_ALLOWED = "lambda,s3,iam,sts"

CREDS_HELP = (
    "AWS credentials not configured. "
    "Set env vars: export AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=... (and AWS_SESSION_TOKEN if using temporary creds), "
    "or set AWS_PROFILE=your_profile, "
    "or run: aws configure"
)


def _load_config() -> tuple[str | None, frozenset[str]]:
    """Load region and allowed_services from config file and env. Env overrides config file."""
    region: str | None = None
    allowed_raw: str = _DEFAULT_ALLOWED

    config_path = os.getenv("AWS_MCP_CONFIG") or str(Path.cwd() / "config.toml")
    if os.path.isfile(config_path):
        try:
            with open(config_path, "rb") as f:
                data = tomllib.load(f)
            aws_mcp = data.get("aws_mcp") or data.get("aws-mcp") or {}
            if aws_mcp.get("region"):
                region = str(aws_mcp["region"]).strip()
            if "allowed_services" in aws_mcp:
                svc = aws_mcp["allowed_services"]
                allowed_raw = ",".join(str(s).strip() for s in svc) if isinstance(svc, list) else str(svc)
        except Exception:
            pass

    if os.getenv("AWS_REGION"):
        region = os.getenv("AWS_REGION")
    if os.getenv("AWS_MCP_ALLOWED_SERVICES") is not None:
        allowed_raw = os.getenv("AWS_MCP_ALLOWED_SERVICES", "")

    allowed = frozenset(s.strip().lower() for s in allowed_raw.split(",") if s.strip())
    return region, allowed


REGION, ALLOWED_SERVICES = _load_config()


def _credentials_env_configured() -> bool:
    """True if AWS credential env vars or profile are set (access key + secret, or AWS_PROFILE)."""
    if os.getenv("AWS_ACCESS_KEY_ID") and os.getenv("AWS_SECRET_ACCESS_KEY"):
        return True
    if os.getenv("AWS_PROFILE"):
        return True
    return False


def _warn_if_no_creds() -> None:
    """Print credential recommendation to stderr if env is not configured."""
    if not _credentials_env_configured():
        print(CREDS_HELP, file=sys.stderr)


def _is_credential_error(exc: BaseException) -> bool:
    """True if exception is due to missing or invalid credentials."""
    name = type(exc).__name__
    if "Credentials" in name or "Credential" in name:
        return True
    response = getattr(exc, "response", None)
    if response and isinstance(response, dict):
        code = (response.get("Error") or {}).get("Code", "")
        if code in ("InvalidClientTokenId", "SignatureDoesNotMatch", "UnrecognizedClientException"):
            return True
    return "credential" in str(exc).lower()


def _check_service_allowed(service: str) -> str | None:
    """Returns None if allowed, or an error message if not."""
    if not isinstance(service, str) or not service:
        return "Service name is not provided"
    if service.lower() not in ALLOWED_SERVICES:
        allowed = sorted(ALLOWED_SERVICES) if ALLOWED_SERVICES else ["(none – set allowed_services in config or AWS_MCP_ALLOWED_SERVICES)"]
        return f"Service '{service}' is not allowed. Allowed services: {', '.join(allowed)}"
    return None


@mcp.tool()
async def aws_api_call(service: str, operation: str, parameters: dict) -> dict:
    """Make an AWS API call to the specified service and operation with given parameters.
    Only services in AWS_MCP_ALLOWED_SERVICES can be called.
    Args:
        service (str): The AWS service name (e.g., 's3', 'ec2', 'lambda').
        operation (str): The operation to perform (e.g., 'list_buckets', 'describe_instances', 'list_functions').
        parameters (dict): A dictionary of parameters to pass to the operation.
    Returns:
        dict: The response from the AWS service or an error message.
    """
    err = _check_service_allowed(service)
    if err:
        return {"error": err}
    try:
        session = aioboto3.Session()
        async with session.client(service, region_name=REGION) as client:
            method = getattr(client, operation)
            response = await method(**parameters)
            return response
    except AttributeError:
        return {"error": f"Operation {operation} not found for service {service}"}
    except Exception as e:
        if _is_credential_error(e):
            return {"error": f"{e}. {CREDS_HELP}"}
        return {"error": str(e)}


def main():
    _warn_if_no_creds()
    mcp.run(transport="stdio")
if __name__ == "__main__":
    main()