from enum import Enum
from pydantic import BaseModel


class ContentType(str, Enum):
    type1 = "report"
    type2 = "letter"
    type3 = "article"
    type4 = "book"


class Document(BaseModel):
    title: str
    content: str
    content_type: ContentType
