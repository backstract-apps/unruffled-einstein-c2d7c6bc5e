from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_risk_zones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.RiskZones)
    query = query.filter(and_(models.RiskZones.id == id))

    risk_zones_one = query.first()

    risk_zones_one = (
        (
            risk_zones_one.to_dict()
            if hasattr(risk_zones_one, "to_dict")
            else vars(risk_zones_one)
        )
        if risk_zones_one
        else risk_zones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"risk_zones_one": risk_zones_one},
    }
    return res


async def get_alerts(request: Request, db: Session):

    query = db.query(models.Alerts)

    alerts_all = query.all()
    alerts_all = (
        [new_data.to_dict() for new_data in alerts_all] if alerts_all else alerts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_all": alerts_all},
    }
    return res


async def get_community_feed(request: Request, db: Session):

    query = db.query(models.CommunityFeed)

    community_feed_all = query.all()
    community_feed_all = (
        [new_data.to_dict() for new_data in community_feed_all]
        if community_feed_all
        else community_feed_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_feed_all": community_feed_all},
    }
    return res


async def get_risk_zones(request: Request, db: Session):

    query = db.query(models.RiskZones)

    risk_zones_all = query.all()
    risk_zones_all = (
        [new_data.to_dict() for new_data in risk_zones_all]
        if risk_zones_all
        else risk_zones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"risk_zones_all": risk_zones_all},
    }
    return res


async def get_hazard_reports(request: Request, db: Session):

    query = db.query(models.HazardReports)

    hazard_reports_all = query.all()
    hazard_reports_all = (
        [new_data.to_dict() for new_data in hazard_reports_all]
        if hazard_reports_all
        else hazard_reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hazard_reports_all": hazard_reports_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_risk_zones(
    request: Request,
    db: Session,
    raw_data: schemas.PostRiskZones,
):
    type: str = raw_data.type
    severity_level: str = raw_data.severity_level
    ai_summary: str = raw_data.ai_summary
    confidence_score: float = raw_data.confidence_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "ai_summary": ai_summary,
        "created_at_dt": created_at_dt,
        "severity_level": severity_level,
        "confidence_score": confidence_score,
    }
    new_risk_zones = models.RiskZones(**record_to_be_added)
    db.add(new_risk_zones)
    db.commit()
    # db.refresh(new_risk_zones)
    risk_zones_inserted_record = new_risk_zones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"risk_zones_inserted_record": risk_zones_inserted_record},
    }
    return res


async def put_risk_zones_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRiskZonesId,
):
    id: Union[int, float] = raw_data.id
    type: str = raw_data.type
    severity_level: str = raw_data.severity_level
    ai_summary: str = raw_data.ai_summary
    confidence_score: float = raw_data.confidence_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RiskZones)
    query = query.filter(and_(models.RiskZones.id == id))
    risk_zones_edited_record = query.first()

    if risk_zones_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "ai_summary": ai_summary,
            "created_at_dt": created_at_dt,
            "severity_level": severity_level,
            "confidence_score": confidence_score,
        }.items():
            setattr(risk_zones_edited_record, key, value)

        db.commit()

        # db.refresh(risk_zones_edited_record)

        risk_zones_edited_record = (
            risk_zones_edited_record.to_dict()
            if hasattr(risk_zones_edited_record, "to_dict")
            else vars(risk_zones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"risk_zones_edited_record": risk_zones_edited_record},
    }
    return res


async def get_alerts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    alerts_one = query.first()

    alerts_one = (
        (alerts_one.to_dict() if hasattr(alerts_one, "to_dict") else vars(alerts_one))
        if alerts_one
        else alerts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_one": alerts_one},
    }
    return res


async def post_alerts(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlerts,
):
    zone_id: Union[int, float] = raw_data.zone_id
    title: str = raw_data.title
    message: str = raw_data.message
    severity: str = raw_data.severity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "message": message,
        "zone_id": zone_id,
        "severity": severity,
        "created_at_dt": created_at_dt,
    }
    new_alerts = models.Alerts(**record_to_be_added)
    db.add(new_alerts)
    db.commit()
    # db.refresh(new_alerts)
    alerts_inserted_record = new_alerts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_inserted_record": alerts_inserted_record},
    }
    return res


async def put_alerts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertsId,
):
    id: Union[int, float] = raw_data.id
    zone_id: Union[int, float] = raw_data.zone_id
    title: str = raw_data.title
    message: str = raw_data.message
    severity: str = raw_data.severity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))
    alerts_edited_record = query.first()

    if alerts_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "message": message,
            "zone_id": zone_id,
            "severity": severity,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(alerts_edited_record, key, value)

        db.commit()

        # db.refresh(alerts_edited_record)

        alerts_edited_record = (
            alerts_edited_record.to_dict()
            if hasattr(alerts_edited_record, "to_dict")
            else vars(alerts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_edited_record": alerts_edited_record},
    }
    return res


async def delete_alerts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alerts_deleted = record_to_delete.to_dict()
    else:
        alerts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_deleted": alerts_deleted},
    }
    return res


async def post_community_feed(
    request: Request,
    db: Session,
    raw_data: schemas.PostCommunityFeed,
):
    title: str = raw_data.title
    content: str = raw_data.content
    type: str = raw_data.type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "title": title,
        "content": content,
        "created_at_dt": created_at_dt,
    }
    new_community_feed = models.CommunityFeed(**record_to_be_added)
    db.add(new_community_feed)
    db.commit()
    # db.refresh(new_community_feed)
    community_feed_inserted_record = new_community_feed.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_feed_inserted_record": community_feed_inserted_record},
    }
    return res


async def delete_community_feed_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CommunityFeed)
    query = query.filter(and_(models.CommunityFeed.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        community_feed_deleted = record_to_delete.to_dict()
    else:
        community_feed_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_feed_deleted": community_feed_deleted},
    }
    return res


async def get_hazard_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.HazardReports)
    query = query.filter(and_(models.HazardReports.id == id))

    hazard_reports_one = query.first()

    hazard_reports_one = (
        (
            hazard_reports_one.to_dict()
            if hasattr(hazard_reports_one, "to_dict")
            else vars(hazard_reports_one)
        )
        if hazard_reports_one
        else hazard_reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hazard_reports_one": hazard_reports_one},
    }
    return res


async def post_hazard_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostHazardReports,
):
    user_id: Union[int, float] = raw_data.user_id
    category: str = raw_data.category
    status: str = raw_data.status
    location_text: str = raw_data.location_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "category": category,
        "created_at_dt": created_at_dt,
        "location_text": location_text,
    }
    new_hazard_reports = models.HazardReports(**record_to_be_added)
    db.add(new_hazard_reports)
    db.commit()
    # db.refresh(new_hazard_reports)
    hazard_reports_inserted_record = new_hazard_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hazard_reports_inserted_record": hazard_reports_inserted_record},
    }
    return res


async def put_hazard_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutHazardReportsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    category: str = raw_data.category
    status: str = raw_data.status
    location_text: str = raw_data.location_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.HazardReports)
    query = query.filter(and_(models.HazardReports.id == id))
    hazard_reports_edited_record = query.first()

    if hazard_reports_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "category": category,
            "created_at_dt": created_at_dt,
            "location_text": location_text,
        }.items():
            setattr(hazard_reports_edited_record, key, value)

        db.commit()

        # db.refresh(hazard_reports_edited_record)

        hazard_reports_edited_record = (
            hazard_reports_edited_record.to_dict()
            if hasattr(hazard_reports_edited_record, "to_dict")
            else vars(hazard_reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hazard_reports_edited_record": hazard_reports_edited_record},
    }
    return res


async def delete_hazard_reports_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.HazardReports)
    query = query.filter(and_(models.HazardReports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hazard_reports_deleted = record_to_delete.to_dict()
    else:
        hazard_reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hazard_reports_deleted": hazard_reports_deleted},
    }
    return res


async def get_community_feed_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CommunityFeed)
    query = query.filter(and_(models.CommunityFeed.id == id))

    community_feed_one = query.first()

    community_feed_one = (
        (
            community_feed_one.to_dict()
            if hasattr(community_feed_one, "to_dict")
            else vars(community_feed_one)
        )
        if community_feed_one
        else community_feed_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_feed_one": community_feed_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    location_prefs: str = raw_data.location_prefs
    alert_sensitivity: str = raw_data.alert_sensitivity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "location_prefs": location_prefs,
        "alert_sensitivity": alert_sensitivity,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_community_feed_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCommunityFeedId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    content: str = raw_data.content
    type: str = raw_data.type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CommunityFeed)
    query = query.filter(and_(models.CommunityFeed.id == id))
    community_feed_edited_record = query.first()

    if community_feed_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "title": title,
            "content": content,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(community_feed_edited_record, key, value)

        db.commit()

        # db.refresh(community_feed_edited_record)

        community_feed_edited_record = (
            community_feed_edited_record.to_dict()
            if hasattr(community_feed_edited_record, "to_dict")
            else vars(community_feed_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_feed_edited_record": community_feed_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    location_prefs: str = raw_data.location_prefs
    alert_sensitivity: str = raw_data.alert_sensitivity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "location_prefs": location_prefs,
            "alert_sensitivity": alert_sensitivity,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_risk_zones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.RiskZones)
    query = query.filter(and_(models.RiskZones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        risk_zones_deleted = record_to_delete.to_dict()
    else:
        risk_zones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"risk_zones_deleted": risk_zones_deleted},
    }
    return res
