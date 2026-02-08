from domain.resource import Lambda


class LambdaProvider:

    def __init__(self, session):
        self.lambda_client = session.client("lambda")

    def get(self, name: str) -> Lambda | str:
        try:
            response = self.lambda_client.get_function(FunctionName=name)
        except self.lambda_client.exceptions.ResourceNotFoundException:
             return f"Lambda function {name} not found"

        config = response["Configuration"]

        vpc_config = {
            'SubnetIds': config.get('VpcConfig', {}).get('SubnetIds', []),
            'SecurityGroupIds': config.get('VpcConfig', {}).get('SecurityGroupIds', []),
            'VpcId': config.get('VpcConfig', {}).get('VpcId')
        } if 'VpcConfig' in config else "public"

        triggers = []
        try:
            event_source_mappings = self.lambda_client.list_event_source_mappings(FunctionName=name)
            for mapping in event_source_mappings.get('EventSourceMappings', []):
                triggers.append({
                    'type': mapping.get('EventSourceArn', 'unknown').split(':')[2],  # crude way to get service type
                    'arn': mapping.get('EventSourceArn', 'unknown')
                })
        except Exception:
            return f"Error fetching triggers for Lambda function {name}"

        return Lambda(
            arn=config["FunctionArn"],
            role=config["Role"],
            code_size=config["CodeSize"],
            description=config["Description"],
            version=config["Version"],
            environment_variables=config["Environment"]["Variables"] if "Environment" in config else {},
            state=config["State"],
            last_update_status=config["LastUpdateStatus"],
            package_type=config["PackageType"],
            architectures=config["Architectures"],
            ephemeral_storage=config["EphemeralStorage"],
            logging_config=config["LoggingConfig"],
            last_modified=config["LastModified"],
            type="lambda",
            name=config["FunctionName"],
            account=None,
            handler=config["Handler"],
            runtime=config["Runtime"],
            timeout=config["Timeout"],
            memory=config["MemorySize"],
            vpc_config=vpc_config,
            triggers=triggers,
            environment="dev"
        )

    def list(self):
        paginator = self.lambda_client.get_paginator("list_functions")
        result = []

        for page in paginator.paginate():
            for fn in page["Functions"]:
                vpc_config = {
                    'SubnetIds': fn.get('VpcConfig', {}).get('SubnetIds', []),
                    'SecurityGroupIds': fn.get('VpcConfig', {}).get('SecurityGroupIds', []),
                    'VpcId': fn.get('VpcConfig', {}).get('VpcId')
                } if 'VpcConfig' in fn else "public"

                triggers = []
                try:
                    event_source_mappings = self.lambda_client.list_event_source_mappings(FunctionName=fn["FunctionName"])
                    for mapping in event_source_mappings.get('EventSourceMappings', []):
                        triggers.append({
                            'type': mapping.get('EventSourceArn', 'unknown').split(':')[2],  # crude way to get service type
                            'arn': mapping.get('EventSourceArn', 'unknown')
                        })
                except Exception:
                    pass    
                result.append(Lambda(
                arn=fn["FunctionArn"],
                role=fn["Role"],
                code_size=fn["CodeSize"],
                description=fn["Description"],
                version=fn["Version"],
                environment_variables=fn["Environment"]["Variables"] if "Environment" in fn else {},
                state=fn.get("State", None),
                last_update_status=fn["LastModified"],
                last_modified=fn.get("LastModified", None),
                package_type=fn["PackageType"],
                architectures=fn["Architectures"],
                ephemeral_storage=fn["EphemeralStorage"],
                logging_config=fn["LoggingConfig"],
                type="lambda",
                name=fn["FunctionName"],
                account=None,
                handler=fn["Handler"],
                runtime=fn["Runtime"],
                timeout=fn["Timeout"],
                memory=fn["MemorySize"],
                vpc_config=vpc_config,
                triggers=triggers,
                environment="dev"
                ))

        return result
