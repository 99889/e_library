from sqlalchemy.orm import Session
from models import EBook, Category, Tag, Division, FAQ, Survey, ChatbotContent
from schemas import (
    EBookCreate, EBookUpdate,
    CategoryCreate, CategoryUpdate,
    TagCreate, TagUpdate,
    DivisionCreate, DivisionUpdate,
    FAQCreate, FAQUpdate,
    SurveyCreate, SurveyUpdate,
    ChatbotContentCreate, ChatbotContentUpdate
)


def get_ebook(db: Session, ebook_id: int):
    return db.query(EBook).filter(EBook.id == ebook_id).first()


def get_ebooks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(EBook).offset(skip).limit(limit).all()


def create_ebook(db: Session, ebook: EBookCreate):
    db_ebook = EBook(**ebook.dict())
    db.add(db_ebook)
    db.commit()
    db.refresh(db_ebook)
    return db_ebook


def update_ebook(db: Session, ebook_id: int, ebook: EBookUpdate):
    db_ebook = db.query(EBook).filter(EBook.id == ebook_id).first()
    if db_ebook:
        update_data = ebook.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_ebook, key, value)
        db.commit()
        db.refresh(db_ebook)
    return db_ebook


def delete_ebook(db: Session, ebook_id: int):
    db_ebook = db.query(EBook).filter(EBook.id == ebook_id).first()
    if db_ebook:
        db.delete(db_ebook)
        db.commit()
    return db_ebook


def get_category(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()


def get_categories(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Category).offset(skip).limit(limit).all()


def create_category(db: Session, category: CategoryCreate):
    db_category = Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_category(db: Session, category_id: int, category: CategoryUpdate):
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if db_category:
        update_data = category.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_category, key, value)
        db.commit()
        db.refresh(db_category)
    return db_category


def delete_category(db: Session, category_id: int):
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if db_category:
        db.delete(db_category)
        db.commit()
    return db_category


def get_tag(db: Session, tag_id: int):
    return db.query(Tag).filter(Tag.id == tag_id).first()


def get_tags(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Tag).offset(skip).limit(limit).all()


def create_tag(db: Session, tag: TagCreate):
    db_tag = Tag(**tag.dict())
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag


def update_tag(db: Session, tag_id: int, tag: TagUpdate):
    db_tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if db_tag:
        update_data = tag.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_tag, key, value)
        db.commit()
        db.refresh(db_tag)
    return db_tag


def delete_tag(db: Session, tag_id: int):
    db_tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if db_tag:
        db.delete(db_tag)
        db.commit()
    return db_tag


def get_division(db: Session, division_id: int):
    return db.query(Division).filter(Division.id == division_id).first()


def get_divisions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Division).offset(skip).limit(limit).all()


def create_division(db: Session, division: DivisionCreate):
    db_division = Division(**division.dict())
    db.add(db_division)
    db.commit()
    db.refresh(db_division)
    return db_division


def update_division(db: Session, division_id: int, division: DivisionUpdate):
    db_division = db.query(Division).filter(Division.id == division_id).first()
    if db_division:
        update_data = division.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_division, key, value)
        db.commit()
        db.refresh(db_division)
    return db_division


def delete_division(db: Session, division_id: int):
    db_division = db.query(Division).filter(Division.id == division_id).first()
    if db_division:
        db.delete(db_division)
        db.commit()
    return db_division


def get_faq(db: Session, faq_id: int):
    return db.query(FAQ).filter(FAQ.id == faq_id).first()


def get_faqs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(FAQ).offset(skip).limit(limit).all()


def create_faq(db: Session, faq: FAQCreate):
    db_faq = FAQ(**faq.dict())
    db.add(db_faq)
    db.commit()
    db.refresh(db_faq)
    return db_faq


def update_faq(db: Session, faq_id: int, faq: FAQUpdate):
    db_faq = db.query(FAQ).filter(FAQ.id == faq_id).first()
    if db_faq:
        update_data = faq.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_faq, key, value)
        db.commit()
        db.refresh(db_faq)
    return db_faq


def delete_faq(db: Session, faq_id: int):
    db_faq = db.query(FAQ).filter(FAQ.id == faq_id).first()
    if db_faq:
        db.delete(db_faq)
        db.commit()
    return db_faq


def get_survey(db: Session, survey_id: int):
    return db.query(Survey).filter(Survey.id == survey_id).first()


def get_surveys(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Survey).offset(skip).limit(limit).all()


def create_survey(db: Session, survey: SurveyCreate):
    db_survey = Survey(**survey.dict())
    db.add(db_survey)
    db.commit()
    db.refresh(db_survey)
    return db_survey


def update_survey(db: Session, survey_id: int, survey: SurveyUpdate):
    db_survey = db.query(Survey).filter(Survey.id == survey_id).first()
    if db_survey:
        update_data = survey.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_survey, key, value)
        db.commit()
        db.refresh(db_survey)
    return db_survey


def delete_survey(db: Session, survey_id: int):
    db_survey = db.query(Survey).filter(Survey.id == survey_id).first()
    if db_survey:
        db.delete(db_survey)
        db.commit()
    return db_survey


def get_chatbot_content(db: Session, content_id: int):
    return db.query(ChatbotContent).filter(ChatbotContent.id == content_id).first()


def get_chatbot_contents(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ChatbotContent).offset(skip).limit(limit).all()


def create_chatbot_content(db: Session, content: ChatbotContentCreate):
    db_content = ChatbotContent(**content.dict())
    db.add(db_content)
    db.commit()
    db.refresh(db_content)
    return db_content


def update_chatbot_content(db: Session, content_id: int, content: ChatbotContentUpdate):
    db_content = db.query(ChatbotContent).filter(ChatbotContent.id == content_id).first()
    if db_content:
        update_data = content.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_content, key, value)
        db.commit()
        db.refresh(db_content)
    return db_content


def delete_chatbot_content(db: Session, content_id: int):
    db_content = db.query(ChatbotContent).filter(ChatbotContent.id == content_id).first()
    if db_content:
        db.delete(db_content)
        db.commit()
    return db_content