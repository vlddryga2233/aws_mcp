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

### GitHub and Atlassian MCP servers

A project-level `.cursor/mcp.json` in this repo includes **GitHub** and **Atlassian** MCP servers. Adjust paths and tokens as below.

#### GitHub MCP

1. Create a [GitHub Personal Access Token](https://github.com/settings/tokens) (classic) with at least the **repo** scope.
2. In `.cursor/mcp.json`, replace `YOUR_GITHUB_PAT_HERE` in the `github` server’s `env.GITHUB_PERSONAL_ACCESS_TOKEN` with your token (or set the env var in your shell if your editor expands it).
3. **Optional (Docker):** Use the official GitHub MCP image instead of npx:
   ```json
   "github": {
     "command": "docker",
     "args": ["run", "-i", "--rm", "ghcr.io/github/github-mcp-server"],
     "env": { "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_TOKEN" }
   }
   ```
   Requires Docker; token can also be passed via `-e GITHUB_PERSONAL_ACCESS_TOKEN=...` in `args`.

#### Atlassian MCP (Jira, Confluence, Compass)

- Uses the **remote** server at `https://mcp.atlassian.com/v1/mcp` (no local command).
- On first use, Cursor will open a browser for **OAuth 2.1** sign-in to your Atlassian Cloud site.
- Requires an Atlassian Cloud site with Jira and/or Confluence.
- **Older Cursor:** If the `url` type is not supported, use the proxy:
  ```json
  "Atlassian-MCP-Server": {
    "command": "npx",
    "args": ["-y", "mcp-remote", "https://mcp.atlassian.com/v1/mcp"]
  }
  ```
  (Node.js v18+ and npx required; keep the terminal session running if your client runs the command.)

#### Paths

- Update **aws-mcp** `command` and `args` so `"/path/to/uv"` and `"/path/to/projects/aws_mcp"` point to your `uv` binary and this project directory.