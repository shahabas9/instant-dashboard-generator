from pydantic import BaseModel

class DashboardRequest(BaseModel):
    json_input: str
    prompt: str

class DashboardResponse(BaseModel):
    html: str
