from tracemalloc import start
from sqlalchemy import Column, Integer, Float, DateTime, String, ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import relationship, mapped_column
from streamlit import connection
from app.database.database import Base



class Well(Base):
    __tablename__ = "well"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String, unique=True, nullable=False)

    sections = relationship("Section", back_populates="well")

class Section(Base):

    __tablename__ = "section"

    id = mapped_column(Integer, primary_key=True)
    well_id = mapped_column(ForeignKey("well.id"), nullable=False)
    section_name = mapped_column(String, nullable=False)

    start_time = mapped_column(DateTime, nullable=False)
    end_time =  mapped_column(DateTime, nullable=False)

    start_depth = mapped_column(Float, nullable=False)
    end_depth = mapped_column(Float, nullable=False)
    max_md = mapped_column(Float, nullable=True)
    max_tvd = mapped_column(Float, nullable=True)

    avg_rop = mapped_column(Float, nullable=False)
    max_rop = mapped_column(Float, nullable=False)
    avg_torque = mapped_column(Float, nullable=False)
    max_torque = mapped_column(Float, nullable=False)
    avg_wob = mapped_column(Float, nullable=False)
    max_wob = mapped_column(Float, nullable=False)
    avg_rpm = mapped_column(Float, nullable=False)
    max_rpm = mapped_column(Float, nullable=False)
    avg_spp = mapped_column(Float, nullable=False)
    max_spp = mapped_column(Float, nullable=False)
    avg_qin = mapped_column(Float, nullable=False)
    max_qin = mapped_column(Float, nullable=False)
    avg_rho_in = mapped_column(Float, nullable=False)
    max_rho_in = mapped_column(Float, nullable=False)
    avg_hl = mapped_column(Float, nullable=False)
    max_hl = mapped_column(Float, nullable=False)
    total_drilling_time = mapped_column(Float, nullable=False)  # in hours
    total_tripping_time = mapped_column(Float, nullable=False)   # in hours
    total_connection_time = mapped_column(Float, nullable=False)  # in hours
    total_other_non_drilling_time = mapped_column(Float, nullable=False)  # in hours

    well = relationship("Well", back_populates="sections")
    data = relationship("SectionData", back_populates="section")

    __table_args__ = (
        UniqueConstraint("well_id", "section_name", name="uq_well_section"),
    )

class SectionData(Base):

    __tablename__ = "section_data"

    id = mapped_column(Integer, primary_key=True)
    section_id = mapped_column(ForeignKey("section.id"), nullable=False, index=True)

    # Timestamp
    timestamp = mapped_column(DateTime, nullable=False)
    
    
    # Depth columns
    hdep = mapped_column(Float, nullable=False)
    hdtv = mapped_column(Float, nullable=True)
    
    # ASM Data
    asmtvd1_t = mapped_column(Float, nullable=True)
    asmtvd2_t = mapped_column(Float, nullable=True)
    asmtvd3_t = mapped_column(Float, nullable=True)
    asmdep1_t = mapped_column(Float, nullable=True)
    asmdep2_t = mapped_column(Float, nullable=True)
    asmdep3_t = mapped_column(Float, nullable=True)
    asmecd1_t = mapped_column(Float, nullable=True)
    asmecd2_t = mapped_column(Float, nullable=True)
    
    # Pressure & Flow
    sppavg = mapped_column(Float, nullable=True)
    asmpim1_t = mapped_column(Float, nullable=True)
    asmpam1_t = mapped_column(Float, nullable=True)
    asmpam2_t = mapped_column(Float, nullable=True)
    asmpam3_t = mapped_column(Float, nullable=True)
    p_choke = mapped_column(Float, nullable=True)
    qin = mapped_column(Float, nullable=True)
    qout = mapped_column(Float, nullable=True)
    
    # Density
    rho_in = mapped_column(Float, nullable=True)
    rho_out = mapped_column(Float, nullable=True)

    # ROP & Torque
    rop = mapped_column(Float, nullable=True)
    torque = mapped_column(Float, nullable=True)

    #Directional Drilling
    inclination = mapped_column(Float, nullable=True)
    azimuth = mapped_column(Float, nullable=True) 
    
    # Drilling event flags
    drilling = mapped_column(Integer, nullable=False)  # 1 for drilling, 0 for non-drilling
    trip = mapped_column(Integer, nullable=False)       # 1 for tripping, 0 for non-tripping
    connections = mapped_column(Integer, nullable=False)
    other_non_drilling = mapped_column(Integer, nullable=False)  # 1 for other non-drilling events, 0 for drilling events
    
    #Hook Load - RPM - BPOS - TEMP
    hl = mapped_column(Float, nullable=True)
    rpm = mapped_column(Float, nullable=True)
    bit_position = mapped_column(Float, nullable=True)
    temp = mapped_column(Float, nullable=True)
    wob = mapped_column(Float, nullable=True)


    section = relationship("Section", back_populates="data")


Index("idx_section_timestamp", SectionData.section_id, SectionData.timestamp)
Index("idx_section_hdep", SectionData.section_id, SectionData.hdep)
