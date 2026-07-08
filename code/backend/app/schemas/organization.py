from datetime import datetime

from pydantic import BaseModel


class OrganizationSummary(BaseModel):
    id: str
    name: str
    slug: str
    role: str
    created_at: datetime
