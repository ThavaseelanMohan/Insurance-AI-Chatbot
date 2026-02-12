from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

from underwriting import UnderwritingModel
from claims import ClaimsModel
from logger_config import logger

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

underwriting_model = UnderwritingModel()
claims_model = ClaimsModel()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/underwrite")
async def underwrite(
    age: int = Form(...),
    bmi: float = Form(...),
    smoker: int = Form(...),
    diabetes: int = Form(...)
):
    result = underwriting_model.predict(age, bmi, smoker, diabetes)
    return {"risk_level": result}


@app.post("/claim")
async def claim(
    claim_amount: int = Form(...),
    hospital_days: int = Form(...),
    pre_existing: int = Form(...)
):
    result = claims_model.predict(claim_amount, hospital_days, pre_existing)
    return {"claim_status": result}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
