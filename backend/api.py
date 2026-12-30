"""
AgroLogic AI - FastAPI Backend
CCS2582 Knowledge Representation - Group 02
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.diagnosis_service import (
    diagnose,
    get_crop_symptoms,
    get_crops,
    get_disease_profile,
)
from backend.prolog_bridge import PrologBridgeError

app = FastAPI(
    title="AgroLogic AI API",
    description="Prolog-backed crop disease identification and advisory API (CCS2582 Group 02).",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class DiagnoseRequest(BaseModel):
    crop_id: str = Field(..., examples=["rice"])
    confirmed_symptoms: list[str] = Field(
        default_factory=list,
        examples=[["spindle_shaped_lesions", "grey_lesion_centres"]],
    )
    absent_symptoms: list[str] = Field(default_factory=list)
    uncertain_symptoms: list[str] = Field(default_factory=list)
    language: str = Field(default="en", examples=["en"])


@app.get("/")
def health_check():
    return {"status": "ok", "service": "AgroLogic AI API"}


@app.get("/api/crops")
def list_crops():
    try:
        return {"crops": get_crops()}
    except PrologBridgeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/crops/{crop_id}/symptoms")
def list_crop_symptoms(crop_id: str):
    try:
        return {"crop_id": crop_id, "symptoms": get_crop_symptoms(crop_id)}
    except PrologBridgeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/diseases/{disease_id}")
def disease_profile(disease_id: str):
    try:
        return get_disease_profile(disease_id)
    except PrologBridgeError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/api/diagnose")
def run_diagnosis(payload: DiagnoseRequest):
    try:
        return diagnose(
            crop_id=payload.crop_id,
            confirmed_symptoms=payload.confirmed_symptoms,
            absent_symptoms=payload.absent_symptoms,
            uncertain_symptoms=payload.uncertain_symptoms,
            language=payload.language,
        )
    except PrologBridgeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
