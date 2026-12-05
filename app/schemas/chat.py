from pydantic import BaseModel, Field # A schema defines the structure and validation rules for 
                                      # data entering or leaving your API.

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    thread_id: str = Field(..., min_length=1)

class ChatResponse(BaseModel):
    answer: str
    thread_id: str