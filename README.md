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

## Installation

### VS Code
mcp.json
```json
{
	"servers": {
		"aws-mcp": {
      		"command": "/path/to/uv",
      		"args": [
			  "--directory",
      		  "/path/to/project/aws_mcp",
      		  "run",
      		  "main.py"
      		]
    	},
         "awslabs.aws-documentation-mcp-server": {
            "command": "uvx",
            "args": ["awslabs.aws-documentation-mcp-server@latest"],
            "env": {
              "FASTMCP_LOG_LEVEL": "ERROR",
              "AWS_DOCUMENTATION_PARTITION": "aws",
              "MCP_USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            },
        "disabled": false,
        "autoApprove": []
        }
}
```

### Cursore
mcp.json
```json
{
  "mcpServers": {
    "aws-mcp": {
      "command": "/path/to/uv",
      "args": [
        "--directory",
        "/path/to/projects/aws_mcp",
        "run", 
        "main.py"
      ]
    },
    "awslabs.aws-documentation-mcp-server": {
      "command": "uvx",
      "args": ["awslabs.aws-documentation-mcp-server@latest"],
      "env": {
        "FASTMCP_LOG_LEVEL": "ERROR",
        "AWS_DOCUMENTATION_PARTITION": "aws",
        "MCP_USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```