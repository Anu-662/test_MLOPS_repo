from pydantic import BaseModel, Field

class PredictRequest(BaseModel):
    surface: float = Field(gt=0)
    rooms: int = Field(ge=0)

class PredictResponse(BaseModel):
    estimated_price: float
