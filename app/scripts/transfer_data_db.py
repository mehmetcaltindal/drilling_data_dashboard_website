import pandas as pd
import pickle
from sqlalchemy.orm import Session
from app.database.database import engine, Base
from app.models.sections import *  
from scripts.load_data import DrillingDataProcessor
from scripts.config import *
import re

wellname = "A"

processor = DrillingDataProcessor()

for section in data_info:
    df = []
    for r in section["Ranges"]:

        if section["Transfer_Type"] == 1:
            d = processor.load_data(r["File"], r["Start"], r["Finish"])
        else:
            d =  processor.load_csvs(r["File"], r["Start"], r["Finish"])
        df.append(d)
    df = pd.concat(df)


    df = processor.drilling_events(df)
    df = processor.unit_check(section["file_str"], df)
    df = processor.column_mapping(df)
    df = processor.required_columns(df)

    df = df.reset_index(drop=True)

    float_cols = df.select_dtypes(include='float').columns
    df[float_cols] = df[float_cols].round(2)


    with Session(engine) as session:

        # Get Well
        well_name = wellname
        well = session.query(Well).filter_by(name=well_name).first()

        if not well:
            well = Well(name=well_name)
            session.add(well)
            session.flush()  # get well.id

        # Compute Section data
        section_data = {
            "well_id": well.id,
            "section_name": section["Section"],
            "start_time": df["timestamp"].min(),
            "end_time": df["timestamp"].max(),
            "start_depth": float(df["hdep"].min()),
            "end_depth": float(df["hdep"].max()),
            "max_md": float(df["hdep"].max()),
            "max_tvd": float(df["hdtv"].max()),
            "max_rop": float(df["rop"].max()),
            "avg_rop": float(df["rop"].mean()),
            "max_torque": float(df["torque"].max()),
            "avg_torque": float(df["torque"].mean()),
            "max_wob": float(df["wob"].max()),
            "avg_wob": float(df["wob"].mean()),
            "max_rpm": float(df["rpm"].max()),
            "avg_rpm": float(df["rpm"].mean()),
            "max_spp": float(df["sppavg"].max()),
            "avg_spp": float(df["sppavg"].mean()),
            "max_qin": float(df["qin"].max()),
            "avg_qin": float(df["qin"].mean()),
            "max_rho_in": float(df["rho_in"].max()),
            "avg_rho_in": float(df["rho_in"].mean()),
            "max_hl": float(df["hl"].max()),
            "avg_hl": float(df["hl"].mean()),
            "total_drilling_time": float(df[df["drilling"] == 1].shape[0] ), 
            "total_tripping_time": float(df[df["trip"] == 1].shape[0] ),
            "total_connection_time": float(df[df["connections"] == 1].shape[0] ),
            "total_other_non_drilling_time": float(df[df["other_non_drilling"] == 1].shape[0] )
            
        }

        section_id = session.execute(
            Section.__table__.insert().returning(Section.id),
            section_data
        ).scalar_one()

        # SectionData mappings
        mappings = []
        for row in df.to_dict(orient="records"):
            mappings.append({
                "section_id": section_id,
                "timestamp": row["timestamp"],
                "hdep": row["hdep"],
                "wob": row["wob"],
                "rop": row["rop"],
                "torque": row["torque"],
                "drilling": row["drilling"],
                "trip": row.get("trip", 0),
                "connections": row.get("connections", 0),
                "other_non_drilling": row.get("other_non_drilling", 0),
                "hdtv": row.get("hdtv"),
                "asmtvd1_t": row.get("asmtvd1_t"),
                "asmtvd2_t": row.get("asmtvd2_t"),
                "asmtvd3_t": row.get("asmtvd3_t"),
                "asmdep1_t": row.get("asmdep1_t"),
                "asmdep2_t": row.get("asmdep2_t"),
                "asmdep3_t": row.get("asmdep3_t"),
                "asmecd1_t": row.get("asmecd1_t"),
                "asmecd2_t": row.get("asmecd2_t"),
                "sppavg": row.get("sppavg"),
                "asmpim1_t": row.get("asmpim1_t"),
                "asmpam1_t": row.get("asmpam1_t"),
                "asmpam2_t": row.get("asmpam2_t"),
                "asmpam3_t": row.get("asmpam3_t"),
                "p_choke": row.get("p_choke"),
                "qin": row.get("qin"),
                "qout": row.get("qout"),
                "rho_in": row.get("rho_in"),
                "rho_out": row.get("rho_out"),
                "inclination": row.get("inclination"),
                "azimuth": row.get("azimuth"),
                "hl": row.get("hl"),
                "rpm": row.get("rpm"),
                "bit_position": row.get("bit_position"),
                "temp": row.get("temp")
            })

        # bulk insert SectionData
        session.bulk_insert_mappings(SectionData, mappings)

        session.commit()

    print("Transfer complete using bulk_insert_mappings()")

