import operator
from typing import Annotated, TypedDict, List

class AttackState(TypedDict):
    target: str
    recon_data: str
    plan: List[str]
    identified_user: str  # New field for dynamic targeting
    attacks_attempted: Annotated[List[str], operator.add]
    execution_results: Annotated[List[str], operator.add]
    is_compromised: bool
    logs: Annotated[List[str], operator.add]
    remediation_report: str

