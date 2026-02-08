from dataclasses import dataclass

@dataclass
class Resource:
    type: str
    name: str
    account: str | None

@dataclass
class Storage(Resource):
    arn: str
    public: bool
    encrypted: bool
    versioned: bool
    lifecycle_rules: list[dict] | None
    replication: dict | None
    acl: str | None

@dataclass
class Lambda(Resource):
    arn: str
    runtime: str
    role: str
    handler: str
    code_size: int
    description: str
    timeout: int
    memory: int
    last_modified: str
    version: str
    environment_variables: dict
    state: str | None
    last_update_status: str | None
    package_type: str
    architectures: list
    ephemeral_storage: dict
    logging_config: dict
    vpc_config: dict[str , list[str]] | str
    triggers: list[dict]
    environment: str

@dataclass
class Certificate(Resource):
    domain_name: str
    arn: str
    subject_alternative_names: list[str]
    managed_by: str
    domain_validation_options: list[dict]
    serial: str
    subject: str
    issuer: str
    created_at: str
    issued_at: str
    imported_at: str
    status: str
    revoked_at: str | None
    revocation_reason: str | None
    not_before: str
    not_after: str
    key_algorithm: str
    signature_algorithm: str
    in_use_by: list[str]
    failure_reason: str | None
    type: str
    certificate_type: str
    renewal_summary: dict | None
    options: dict | None

class AmiImage(Resource):
    id: str
    arn: str
    owner_account: str
    creation_date: str
    public: bool
    state: str
    encrypted: bool
    virtualization_type: str
    platform: str | None
    architecture: str
