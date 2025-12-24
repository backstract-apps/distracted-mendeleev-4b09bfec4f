from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Facilities(BaseModel):
    manager_user_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    default_hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadFacilities(BaseModel):
    manager_user_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    default_hourly_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Courts(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    sport_type: Optional[str]=None
    surface_type: Optional[str]=None
    is_active: Optional[int]=None


class ReadCourts(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    sport_type: Optional[str]=None
    surface_type: Optional[str]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    court_id: Optional[int]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    court_id: Optional[int]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PostFacilities(BaseModel):
    manager_user_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    default_hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFacilitiesId(BaseModel):
    id: int = Field(...)
    manager_user_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    default_hourly_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    court_id: Optional[int]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    court_id: Optional[int]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourts(BaseModel):
    facility_id: Optional[int]=None
    name: Optional[str]=None
    sport_type: Optional[str]=None
    surface_type: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutCourtsId(BaseModel):
    id: int = Field(...)
    facility_id: Optional[int]=None
    name: Optional[str]=None
    sport_type: Optional[str]=None
    surface_type: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCourtsIdQueryParams(BaseModel):
    """Query parameter validation for get_courts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCourtsIdQueryParams(BaseModel):
    """Query parameter validation for delete_courts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
