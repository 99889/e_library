from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class TagBase(BaseModel):
    name: str


class TagCreate(TagBase):
    pass


class TagUpdate(TagBase):
    pass


class Tag(TagBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class EBookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    category_id: Optional[int] = None


class EBookCreate(EBookBase):
    pass


class EBookUpdate(EBookBase):
    pass


class EBook(EBookBase):
    id: int
    file_path: str
    created_at: datetime
    updated_at: datetime
    category: Optional[Category] = None
    tags: List[Tag] = []
    
    class Config:
        from_attributes = True


class DivisionBase(BaseModel):
    name: str
    description: Optional[str] = None


class DivisionCreate(DivisionBase):
    pass


class DivisionUpdate(DivisionBase):
    pass


class Division(DivisionBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class FAQBase(BaseModel):
    question: str
    answer: str


class FAQCreate(FAQBase):
    pass


class FAQUpdate(FAQBase):
    pass


class FAQ(FAQBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SurveyBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_active: Optional[int] = 1


class SurveyCreate(SurveyBase):
    pass


class SurveyUpdate(SurveyBase):
    pass


class Survey(SurveyBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ChatbotContentBase(BaseModel):
    intent: str
    response: str


class ChatbotContentCreate(ChatbotContentBase):
    pass


class ChatbotContentUpdate(ChatbotContentBase):
    pass


class ChatbotContent(ChatbotContentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True