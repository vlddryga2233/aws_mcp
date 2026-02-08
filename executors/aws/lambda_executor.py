from typing import Any

class LambdaExecutor:
    def __init__(self, session):
        self.lambda_client = session.client("lambda")

    def update(self, name: str, params: dict) -> str:
        """
        Динамически формирует kwargs и вызывает update_function_configuration.
        Не меняет код функции — для кода используйте update_function_code отдельно.
        """
        try:
            payload: dict[str, Any] = {"FunctionName": name}
            # Разрешённые поля и их прямые соответствия boto3
            mapping = {
                "runtime": "Runtime",
                "handler": "Handler",
                "role": "Role",
                "timeout": "Timeout",
                "memory": "MemorySize",
                "description": "Description",
                "kms_key_arn": "KMSKeyArn",
                "layers": "Layers",
            }

            for k, v in params.items():
                if k in mapping:
                    payload[mapping[k]] = v
                elif k == "environment_variables" and isinstance(v, dict):
                    # ожидать словарь переменных окружения
                    payload["Environment"] = {"Variables": v}
                elif k == "vpc_config" and isinstance(v, dict):
                    # ожидать {'SubnetIds': [...], 'SecurityGroupIds': [...]}
                    payload["VpcConfig"] = v
                elif k == "tracing_config" and isinstance(v, dict):
                    payload["TracingConfig"] = v
                else:
                    return f"Unsupported update parameter: {k}"

            # Если нет полей для обновления — ничего не делать
            if len(payload) <= 1:
                return "No supported parameters provided for update"

            resp = self.lambda_client.update_function_configuration(**payload)
            return f"Update initiated for {name}: {resp.get('LastUpdateStatus', 'unknown')}"
        except self.lambda_client.exceptions.ResourceNotFoundException:
            return f"Lambda function {name} not found"
        except Exception as e:
            return f"Error updating Lambda function {name}: {e}"
    
    def create(self, name: str, params: dict) -> str:
        try:
            payload: dict[str, Any] = {
                "FunctionName": name,
                "Runtime": params["runtime"],
                "Role": params["role"],
                "Handler": params["handler"],
                "Code": {"ZipFile": params["code_zip"]},
            }
            optional_fields = ["description", "timeout", "memory", "kms_key_arn", "layers", "environment_variables", "vpc_config", "tracing_config"]
            for field in optional_fields:
                if field in params:
                    if field == "environment_variables" and isinstance(params[field], dict):
                        payload["Environment"] = {"Variables": params[field]}
                    elif field == "vpc_config" and isinstance(params[field], dict):
                        payload["VpcConfig"] = params[field]
                    elif field == "tracing_config" and isinstance(params[field], dict):
                        payload["TracingConfig"] = params[field]
                    else:
                        mapping = {
                            "description": "Description",
                            "timeout": "Timeout",
                            "memory": "MemorySize",
                            "kms_key_arn": "KMSKeyArn",
                            "layers": "Layers",
                        }
                        if field in mapping:
                            payload[mapping[field]] = params[field]

            resp = self.lambda_client.create_function(**payload)
            return f"Lambda function {name} created successfully with ARN: {resp.get('FunctionArn', 'unknown')}"
        except self.lambda_client.exceptions.ResourceConflictException:
            return f"Lambda function {name} already exists"
        except Exception as e:
            return f"Error creating Lambda function {name}: {e}"

    def delete(self, name: str) -> str:
        try:
            self.lambda_client.delete_function(FunctionName=name)
            return f"Lambda function {name} deleted successfully"
        except self.lambda_client.exceptions.ResourceNotFoundException:
            return f"Lambda function {name} not found"
        except Exception as e:
            return f"Error deleting Lambda function {name}: {e}"