from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import shutil
import os

from database import get_db
import crud
import schemas


ebook_router = APIRouter(prefix="/ebooks", tags=["eBooks"])
category_router = APIRouter(prefix="/categories", tags=["Categories"])
tag_router = APIRouter(prefix="/tags", tags=["Tags"])
division_router = APIRouter(prefix="/divisions", tags=["Divisions"])

faq_router = APIRouter(prefix="/faqs", tags=["FAQs"])
survey_router = APIRouter(prefix="/surveys", tags=["Surveys"])
chatbot_router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@ebook_router.get("/", response_model=List[schemas.EBook])
def read_ebooks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    ebooks = crud.get_ebooks(db, skip=skip, limit=limit)
    return ebooks


@ebook_router.get("/{ebook_id}", response_model=schemas.EBook)
def read_ebook(ebook_id: int, db: Session = Depends(get_db)):
    db_ebook = crud.get_ebook(db, ebook_id=ebook_id)
    if db_ebook is None:
        raise HTTPException(status_code=404, detail="eBook not found")
    return db_ebook


@ebook_router.post("/", response_model=schemas.EBook)
def create_ebook(
    title: str,
    author: str,
    file: UploadFile = File(...),
    description: str = None,
    category_id: int = None,
    db: Session = Depends(get_db)
):
    file_location = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_location, "wb+") as file_object:
        shutil.copyfileobj(file.file, file_object)
    
    ebook_data = schemas.EBookCreate(
        title=title,
        author=author,
        description=description,
        category_id=category_id
    )
    
    db_ebook = crud.create_ebook(db=db, ebook=ebook_data)
    db_ebook.file_path = file_location
    db.commit()
    db.refresh(db_ebook)
    
    return db_ebook


@ebook_router.put("/{ebook_id}", response_model=schemas.EBook)
def update_ebook(ebook_id: int, ebook: schemas.EBookUpdate, db: Session = Depends(get_db)):
    db_ebook = crud.update_ebook(db, ebook_id=ebook_id, ebook=ebook)
    if db_ebook is None:
        raise HTTPException(status_code=404, detail="eBook not found")
    return db_ebook


@ebook_router.delete("/{ebook_id}")
def delete_ebook(ebook_id: int, db: Session = Depends(get_db)):
    db_ebook = crud.delete_ebook(db, ebook_id=ebook_id)
    if db_ebook is None:
        raise HTTPException(status_code=404, detail="eBook not found")
    return {"message": "eBook deleted successfully"}


@category_router.get("/", response_model=List[schemas.Category])
def read_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    categories = crud.get_categories(db, skip=skip, limit=limit)
    return categories


@category_router.get("/{category_id}", response_model=schemas.Category)
def read_category(category_id: int, db: Session = Depends(get_db)):
    db_category = crud.get_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category


@category_router.post("/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db=db, category=category)


@category_router.put("/{category_id}", response_model=schemas.Category)
def update_category(category_id: int, category: schemas.CategoryUpdate, db: Session = Depends(get_db)):
    db_category = crud.update_category(db, category_id=category_id, category=category)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category


@category_router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    db_category = crud.delete_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}


@tag_router.get("/", response_model=List[schemas.Tag])
def read_tags(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tags = crud.get_tags(db, skip=skip, limit=limit)
    return tags


@tag_router.get("/{tag_id}", response_model=schemas.Tag)
def read_tag(tag_id: int, db: Session = Depends(get_db)):
    db_tag = crud.get_tag(db, tag_id=tag_id)
    if db_tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return db_tag


@tag_router.post("/", response_model=schemas.Tag)
def create_tag(tag: schemas.TagCreate, db: Session = Depends(get_db)):
    return crud.create_tag(db=db, tag=tag)


@tag_router.put("/{tag_id}", response_model=schemas.Tag)
def update_tag(tag_id: int, tag: schemas.TagUpdate, db: Session = Depends(get_db)):
    db_tag = crud.update_tag(db, tag_id=tag_id, tag=tag)
    if db_tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return db_tag


@tag_router.delete("/{tag_id}")
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    db_tag = crud.delete_tag(db, tag_id=tag_id)
    if db_tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return {"message": "Tag deleted successfully"}


@division_router.get("/", response_model=List[schemas.Division])
def read_divisions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    divisions = crud.get_divisions(db, skip=skip, limit=limit)
    return divisions


@division_router.get("/{division_id}", response_model=schemas.Division)
def read_division(division_id: int, db: Session = Depends(get_db)):
    db_division = crud.get_division(db, division_id=division_id)
    if db_division is None:
        raise HTTPException(status_code=404, detail="Division not found")
    return db_division


@division_router.post("/", response_model=schemas.Division)
def create_division(division: schemas.DivisionCreate, db: Session = Depends(get_db)):
    return crud.create_division(db=db, division=division)


@division_router.put("/{division_id}", response_model=schemas.Division)
def update_division(division_id: int, division: schemas.DivisionUpdate, db: Session = Depends(get_db)):
    db_division = crud.update_division(db, division_id=division_id, division=division)
    if db_division is None:
        raise HTTPException(status_code=404, detail="Division not found")
    return db_division


@division_router.delete("/{division_id}")
def delete_division(division_id: int, db: Session = Depends(get_db)):
    db_division = crud.delete_division(db, division_id=division_id)
    if db_division is None:
        raise HTTPException(status_code=404, detail="Division not found")
    return {"message": "Division deleted successfully"}


@faq_router.get("/", response_model=List[schemas.FAQ])
def read_faqs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    faqs = crud.get_faqs(db, skip=skip, limit=limit)
    return faqs


@faq_router.post("/", response_model=schemas.FAQ)
def create_faq(faq: schemas.FAQCreate, db: Session = Depends(get_db)):
    return crud.create_faq(db=db, faq=faq)


@faq_router.put("/{faq_id}", response_model=schemas.FAQ)
def update_faq(faq_id: int, faq: schemas.FAQUpdate, db: Session = Depends(get_db)):
    db_faq = crud.update_faq(db, faq_id=faq_id, faq=faq)
    if db_faq is None:
        raise HTTPException(status_code=404, detail="FAQ not found")
    return db_faq


@faq_router.delete("/{faq_id}")
def delete_faq(faq_id: int, db: Session = Depends(get_db)):
    db_faq = crud.delete_faq(db, faq_id=faq_id)
    if db_faq is None:
        raise HTTPException(status_code=404, detail="FAQ not found")
    return {"message": "FAQ deleted successfully"}


@survey_router.get("/", response_model=List[schemas.Survey])
def read_surveys(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    surveys = crud.get_surveys(db, skip=skip, limit=limit)
    return surveys


@survey_router.post("/", response_model=schemas.Survey)
def create_survey(survey: schemas.SurveyCreate, db: Session = Depends(get_db)):
    return crud.create_survey(db=db, survey=survey)


@survey_router.put("/{survey_id}", response_model=schemas.Survey)
def update_survey(survey_id: int, survey: schemas.SurveyUpdate, db: Session = Depends(get_db)):
    db_survey = crud.update_survey(db, survey_id=survey_id, survey=survey)
    if db_survey is None:
        raise HTTPException(status_code=404, detail="Survey not found")
    return db_survey


@survey_router.delete("/{survey_id}")
def delete_survey(survey_id: int, db: Session = Depends(get_db)):
    db_survey = crud.delete_survey(db, survey_id=survey_id)
    if db_survey is None:
        raise HTTPException(status_code=404, detail="Survey not found")
    return {"message": "Survey deleted successfully"}


@chatbot_router.get("/", response_model=List[schemas.ChatbotContent])
def read_chatbot_contents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    contents = crud.get_chatbot_contents(db, skip=skip, limit=limit)
    return contents


@chatbot_router.post("/", response_model=schemas.ChatbotContent)
def create_chatbot_content(content: schemas.ChatbotContentCreate, db: Session = Depends(get_db)):
    return crud.create_chatbot_content(db=db, content=content)


@chatbot_router.put("/{content_id}", response_model=schemas.ChatbotContent)
def update_chatbot_content(content_id: int, content: schemas.ChatbotContentUpdate, db: Session = Depends(get_db)):
    db_content = crud.update_chatbot_content(db, content_id=content_id, content=content)
    if db_content is None:
        raise HTTPException(status_code=404, detail="Chatbot content not found")
    return db_content


@chatbot_router.delete("/{content_id}")
def delete_chatbot_content(content_id: int, db: Session = Depends(get_db)):
    db_content = crud.delete_chatbot_content(db, content_id=content_id)
    if db_content is None:
        raise HTTPException(status_code=404, detail="Chatbot content not found")
    return {"message": "Chatbot content deleted successfully"}