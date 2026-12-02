
from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional, List, Literal, Self

class IncidentInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    incident_id: str
    application: Optional[str] = None
    environment: Optional[str] = None
    source_system: Optional[str] = None
    target_system: Optional[str] = None
    description: str
    business_impact: Optional[str] = None

class IncidentExtractionInput(IncidentInput):
    pass

class IncidentClassificationInput(IncidentInput):
    pass

class ResolutionInput(IncidentInput):
    pass

class RCAInput(IncidentInput):
    pass

class IncidentExtractionOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    incident_id: str
    application: Optional[str]
    environment: Optional[str]
    source_system: Optional[str]
    target_system: Optional[str]
    incident_summary: str
    business_impact: Optional[str]
    reported_symptoms: List[str]
    error_messages: List[str]
    missing_information: List[str]

class IncidentClassificationOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: str
    severity: Literal["Critical", "High", "Medium", "Low"]
    priority: Literal["P1", "P2", "P3", "P4"]
    routing_team: str
    classification_rationale: str
    confidence: float = Field(ge=0, le=1)

class ValidatedClassificationOutput(IncidentClassificationOutput):
    @model_validator(mode="after")
    def validate_priority(self) -> Self:
        expected_priority = {
            "Critical": "P1",
            "High": "P2",
            "Medium": "P3",
            "Low": "P4"
        }
        if self.priority != expected_priority[self.severity]:
            raise ValueError("Severity and priority do not match")
        return self

class PossibleRootCause(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Literal["Confirmed", "Suspected", "Unknown"]
    description: str

class ResolutionOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    incident_understanding: str
    investigation_steps: List[str]
    possible_root_cause: PossibleRootCause
    corrective_actions: List[str]
    verification_steps: List[str]
    escalation_team: str
    risk_level: Literal["Low", "Medium", "High"]

class RCARootCause(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Literal["Confirmed", "Suspected", "Unknown"]
    description: str

class RCAOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    incident_id: str
    executive_summary: str
    root_cause: RCARootCause
    resolution_performed: List[str]
    verification_status: Literal["Verified", "Pending", "Not documented"]
    preventive_actions: List[str]
    final_rca_status: Literal["Finalised", "Provisional", "Pending"]

class ValidatedRCAOutput(RCAOutput):
    @model_validator(mode="after")
    def validate_rca_status(self) -> Self:
        if self.root_cause.status == "Unknown" and self.final_rca_status == "Finalised":
            raise ValueError("Unknown root cause cannot have a Finalised RCA")
        if self.root_cause.status == "Confirmed" and not self.root_cause.description.strip():
            raise ValueError("Confirmed root cause requires a description")
        if self.final_rca_status == "Finalised" and self.verification_status != "Verified":
            raise ValueError("Finalised RCA requires verified recovery")
        return self
