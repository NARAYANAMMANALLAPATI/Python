from fastapi import FastAPI
from .auth.routes import router as auth_router
from .dashboard.routes import router as dashboard_router
from .analytics.routes import router as analytics_router
from .leads.routes import router as leads_router
from .sales.routes import router as sales_router
from .content.routes import router as content_router
from .settings.routes import router as settings_router
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(dashboard_router)
app.include_router(analytics_router)
app.include_router(leads_router)
app.include_router(sales_router)
app.include_router(content_router)
app.include_router(settings_router)
