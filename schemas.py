from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    location_prefs: Optional[str]=None
    alert_sensitivity: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    location_prefs: Optional[str]=None
    alert_sensitivity: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class HazardReports(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    status: Optional[str]=None
    location_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadHazardReports(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    status: Optional[str]=None
    location_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RiskZones(BaseModel):
    type: Optional[str]=None
    severity_level: Optional[str]=None
    ai_summary: Optional[str]=None
    confidence_score: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadRiskZones(BaseModel):
    type: Optional[str]=None
    severity_level: Optional[str]=None
    ai_summary: Optional[str]=None
    confidence_score: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Alerts(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    message: Optional[str]=None
    severity: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAlerts(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    message: Optional[str]=None
    severity: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CommunityFeed(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCommunityFeed(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRiskZones(BaseModel):
    type: Optional[str]=None
    severity_level: Optional[str]=None
    ai_summary: Optional[str]=None
    confidence_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRiskZonesId(BaseModel):
    id: Union[int, float] = Field(...)
    type: Optional[str]=None
    severity_level: Optional[str]=None
    ai_summary: Optional[str]=None
    confidence_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlerts(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    message: Optional[str]=None
    severity: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertsId(BaseModel):
    id: Union[int, float] = Field(...)
    zone_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    message: Optional[str]=None
    severity: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCommunityFeed(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHazardReports(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    status: Optional[str]=None
    location_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHazardReportsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    category: Optional[str]=None
    status: Optional[str]=None
    location_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    location_prefs: Optional[str]=None
    alert_sensitivity: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommunityFeedId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    content: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    location_prefs: Optional[str]=None
    alert_sensitivity: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRiskZonesIdQueryParams(BaseModel):
    """Query parameter validation for get_risk_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommunityFeedIdQueryParams(BaseModel):
    """Query parameter validation for delete_community_feed_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHazardReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_hazard_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHazardReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_hazard_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommunityFeedIdQueryParams(BaseModel):
    """Query parameter validation for get_community_feed_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRiskZonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_risk_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
