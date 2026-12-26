from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

    @field_validator('title')
    @classmethod
    def title_not_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("title most not be blank")
        return value

class TaskRead(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id: int
    title: str
    done: bool
    created_at: datetime

class TaskUpdate(BaseModel): 
    done: bool