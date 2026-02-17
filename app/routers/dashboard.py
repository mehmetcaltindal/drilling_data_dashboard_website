from typing import List, Optional
from fastapi import Response, status, HTTPException, Depends, APIRouter, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database.database import engine, Base, get_db
from app.models.sections import Well, Section, SectionData
from app.schemas.sections import (
    WellResponse,
    SectionResponse,
    SectionDataResponse,
)

router = APIRouter( tags=["dashboard"])

# ── Parameter registry ────────────────────────────────────────────────
PARAM_MAP = {
    "rop":         {"col": "rop",        "unit": "m/h",   "label": "ROP"},
    "wob":         {"col": "wob",        "unit": "kN",    "label": "WOB"},
    "torque":      {"col": "torque",     "unit": "kNm",   "label": "Torque"},
    "rpm":         {"col": "rpm",        "unit": "RPM",   "label": "RPM"},
    "spp":         {"col": "sppavg",     "unit": "bar",   "label": "SPP"},
    "qin":         {"col": "qin",        "unit": "L/s",   "label": "Flow In"},
    "rho_in":      {"col": "rho_in",     "unit": "kg/m³", "label": "Mud Weight In"},
    "hl":          {"col": "hl",         "unit": "kN",    "label": "Hook Load"},
    "inclination": {"col": "inclination","unit": "°",     "label": "Inclination"},
    "azimuth":     {"col": "azimuth",    "unit": "°",     "label": "Azimuth"},
    "temp":        {"col": "temp",       "unit": "°C",    "label": "Temperature"},
    "hdep":        {"col": "hdep",       "unit": "m",     "label": "Measured Depth"},
}

SECTION_STAT_MAP = {
    "rop":    {"avg": "avg_rop",    "max": "max_rop",    "unit": "m/h"},
    "torque": {"avg": "avg_torque", "max": "max_torque", "unit": "kNm"},
    "wob":    {"avg": "avg_wob",    "max": "max_wob",    "unit": "kN"},
    "rpm":    {"avg": "avg_rpm",    "max": "max_rpm",    "unit": "RPM"},
    "spp":    {"avg": "avg_spp",    "max": "max_spp",    "unit": "bar"},
    "qin":    {"avg": "avg_qin",    "max": "max_qin",    "unit": "L/s"},
    "rho_in": {"avg": "avg_rho_in", "max": "max_rho_in", "unit": "kg/m³"},
    "hl":     {"avg": "avg_hl",     "max": "max_hl",     "unit": "kN"},
}


# Wells
@router.get("/wells", response_model=List[WellResponse])
def list_wells(db: Session = Depends(get_db)):
    return db.query(Well).all()


# Sections for a well 
@router.get("/wells/{well_id}/sections", response_model=List[SectionResponse])
def list_sections(well_id: int, db: Session = Depends(get_db)):
    rows = db.query(Section).filter(Section.well_id == well_id).all()
    if not rows:
        raise HTTPException(status_code=404, detail="No sections found for this well")
    print(rows)
    return rows

@router.get("/wells/{well_id}/sections/data", response_model=List[SectionDataResponse])
def get_section_data(
    well_id: int,
    section_ids: Optional[List[int]] = Query(None),
    db: Session = Depends(get_db)
):
    query = (
        db.query(SectionData)
        .join(Section)  # join Section table
        .filter(Section.well_id == well_id)  # filter using Section
    )

  
    if section_ids:
        query = query.filter(SectionData.section_id.in_(section_ids))

    rows = query.all()

    if not rows:
        raise HTTPException(
            status_code=404,
            detail="No matching section data found for this well"
        )

    return rows


