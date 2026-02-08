from domain.registry import register_provider, register_executor, register_planner
from providers.aws.s3_provider import S3Provider
from providers.aws.lambda_provider import LambdaProvider
from providers.aws.acm_provider import AcmProvider
from executors.aws.lambda_executor import LambdaExecutor
from planner.lambda_planner import LambdaUpdatePlanner
from planner.storage_planner import StorageUpdatePlanner

register_provider("storage", S3Provider)
register_provider("lambda", LambdaProvider)

register_executor("lambda", LambdaExecutor)

register_planner("lambda", LambdaUpdatePlanner)
register_planner("storage", StorageUpdatePlanner)