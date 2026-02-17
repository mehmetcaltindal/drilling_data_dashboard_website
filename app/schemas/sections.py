from pydantic import BaseModel,  field_validator
from datetime import datetime
from typing import Optional, List
import math

# Well
class WellBase(BaseModel):
    name: str

class WellResponse(WellBase):
    id: int
    class Config:
        from_attributes = True


# Section (summary / stats) 
class SectionBase(BaseModel):
    well_id: int
    section_name: str
    start_time: datetime
    end_time: datetime
    start_depth: Optional[float]
    end_depth: Optional[float]
    max_md: Optional[float]
    max_tvd: Optional[float]
    avg_rop: Optional[float]
    max_rop: Optional[float]
    avg_torque: Optional[float]
    max_torque: Optional[float]
    avg_wob: Optional[float]
    max_wob: Optional[float]
    avg_rpm: Optional[float]
    max_rpm: Optional[float]
    avg_spp: Optional[float]
    max_spp: Optional[float]
    avg_qin: Optional[float]
    max_qin: Optional[float]
    avg_rho_in: Optional[float]
    max_rho_in: Optional[float]
    avg_hl: Optional[float]
    max_hl: Optional[float]
    total_drilling_time: Optional[float]
    total_tripping_time: Optional[float]
    total_connection_time: Optional[float]
    total_other_non_drilling_time: Optional[float]
 

    @field_validator("*", mode="before")
    @classmethod
    def convert_nan_to_none(cls, v):
        if isinstance(v, float) and math.isnan(v):
            return None
        return v

class SectionResponse(SectionBase):
    id: int
    class Config:
        from_attributes = True


# Section Data 
class SectionDataBase(BaseModel):
    section_id: int
    timestamp: datetime
    hdep: float
    hdtv: Optional[float] = None

    sppavg: Optional[float] = None
    qin: Optional[float] = None
    qout: Optional[float] = None
  
    rop: Optional[float] = None
    torque: Optional[float] = None
    hl: Optional[float] = None
    rpm: Optional[float] = None
    wob: Optional[float] = None
    inclination: Optional[float] = None

    @field_validator("*", mode="before")
    @classmethod
    def convert_nan_to_none(cls, v):
        if isinstance(v, float) and math.isnan(v):
            return None
        return v
  

class SectionDataResponse(SectionDataBase):
    id: int
    class Config:
        from_attributes = True


