from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import (
    ebook_router, category_router, tag_router, division_router,
    faq_router, survey_router, chatbot_router
)
from database import engine, Base


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EaseOps E-Library Admin API",
    description="Admin backend for managing eBooks, categories, and system content",
    version="1.0.0"
)


app.include_router(ebook_router)
app.include_router(category_router)
app.include_router(tag_router)
app.include_router(division_router)
app.include_router(faq_router)
app.include_router(survey_router)
app.include_router(chatbot_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Welcome to EaseOps E-Library Admin API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)