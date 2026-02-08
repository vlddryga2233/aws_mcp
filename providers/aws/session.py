import boto3
from functools import lru_cache

DEFAULT_REGION = "us-east-1"  # Sydney, as a common default for APAC users. Can be overridden by config or env.


@lru_cache
def get_session(account: str | None = None) -> boto3.Session:
    """
    Central AWS authentication entry point.

    Priority:
    1. Explicit account role
    2. SSO profile
    3. Environment variables
    """

    # ---- 1) Assume role for logical account ----
    if account:
        base = boto3.Session()
        sts = base.client("sts")

        role_arn = f"arn:aws:iam::123456789012:role/{account}-access-role"

        
        try:
            creds = sts.assume_role(
                RoleArn=role_arn,
                RoleSessionName="mcp-agent",
            )["Credentials"]
            return boto3.Session(
                aws_access_key_id=creds["AccessKeyId"],
                aws_secret_access_key=creds["SecretAccessKey"],
                aws_session_token=creds["SessionToken"],
                region_name=DEFAULT_REGION,
            )
        except Exception:
            pass

    # ---- 2) Try SSO profile ----
    try:
        return boto3.Session(profile_name="default", region_name=DEFAULT_REGION)
    except Exception:
        pass

    # ---- 3) Fallback to env vars ----
    return boto3.Session(region_name=DEFAULT_REGION)
