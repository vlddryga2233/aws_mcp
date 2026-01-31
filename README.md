# AWS MCP

MCP server for AWS API calls (Lambda, S3, IAM, etc.) via `aws_api_call` and convenience tools.

## Configuration

Settings can come from a **config file** or **environment variables**. Env vars override the config file.

### Config file (TOML)

Use a `config.toml` in the current working directory, or set **`AWS_MCP_CONFIG`** to the config file path.

Copy the example and edit:

```bash
cp config.toml.example config.toml
```

Example `config.toml`:

```toml
[aws_mcp]
region = "us-east-1"
allowed_services = ["lambda", "s3", "iam"]
```

- **`region`** — AWS region for API calls (optional; boto3 default if unset).
- **`allowed_services`** — List of boto3 service names that can be used with `aws_api_call`.

### Environment variables (override config file)

- **`AWS_REGION`** — Overrides `region` from config.
- **`AWS_MCP_ALLOWED_SERVICES`** — Comma-separated list; overrides `allowed_services` from config (e.g. `lambda,s3,iam,ec2`).
- **`AWS_MCP_CONFIG`** — Path to config file (default: `config.toml` in current working directory).

### Allowed services

Only services in the allowlist can be called. Default: `lambda`, `s3`, `iam`. Service names are case-insensitive.
