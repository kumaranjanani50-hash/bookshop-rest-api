from pydantic import BaseModel, Field

class BookSchema(BaseModel):
    title: str
    author: str
    category: str
    price: float = Field(ge=0)
    stock: int = Field(ge=0)