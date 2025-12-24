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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_facilities_id(db: Session, id: int):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    facilities_one = query.first()

    facilities_one = (
        (
            facilities_one.to_dict()
            if hasattr(facilities_one, "to_dict")
            else vars(facilities_one)
        )
        if facilities_one
        else facilities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_one": facilities_one},
    }
    return res


async def post_facilities(db: Session, raw_data: schemas.PostFacilities):
    manager_user_id: int = raw_data.manager_user_id
    name: str = raw_data.name
    address: str = raw_data.address
    default_hourly_rate: float = raw_data.default_hourly_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "address": address,
        "created_at_dt": created_at_dt,
        "manager_user_id": manager_user_id,
        "default_hourly_rate": default_hourly_rate,
    }
    new_facilities = models.Facilities(**record_to_be_added)
    db.add(new_facilities)
    db.commit()
    # db.refresh(new_facilities)
    facilities_inserted_record = new_facilities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_inserted_record": facilities_inserted_record},
    }
    return res


async def put_facilities_id(db: Session, raw_data: schemas.PutFacilitiesId):
    id: int = raw_data.id
    manager_user_id: int = raw_data.manager_user_id
    name: str = raw_data.name
    address: str = raw_data.address
    default_hourly_rate: float = raw_data.default_hourly_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))
    facilities_edited_record = query.first()

    if facilities_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "created_at_dt": created_at_dt,
            "manager_user_id": manager_user_id,
            "default_hourly_rate": default_hourly_rate,
        }.items():
            setattr(facilities_edited_record, key, value)

        db.commit()

        # db.refresh(facilities_edited_record)

        facilities_edited_record = (
            facilities_edited_record.to_dict()
            if hasattr(facilities_edited_record, "to_dict")
            else vars(facilities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_edited_record": facilities_edited_record},
    }
    return res


async def delete_facilities_id(db: Session, id: int):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        facilities_deleted = record_to_delete.to_dict()
    else:
        facilities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_deleted": facilities_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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


async def delete_users_id(db: Session, id: int):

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


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    court_id: int = raw_data.court_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    total_price: float = raw_data.total_price
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "court_id": court_id,
        "end_time_dt": end_time_dt,
        "total_price": total_price,
        "start_time_dt": start_time_dt,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    # db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    court_id: int = raw_data.court_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    total_price: float = raw_data.total_price
    status: str = raw_data.status

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "court_id": court_id,
            "end_time_dt": end_time_dt,
            "total_price": total_price,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        # db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_courts_id(db: Session, id: int):

    query = db.query(models.Courts)
    query = query.filter(and_(models.Courts.id == id))

    courts_one = query.first()

    courts_one = (
        (courts_one.to_dict() if hasattr(courts_one, "to_dict") else vars(courts_one))
        if courts_one
        else courts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courts_one": courts_one},
    }
    return res


async def post_courts(db: Session, raw_data: schemas.PostCourts):
    facility_id: int = raw_data.facility_id
    name: str = raw_data.name
    sport_type: str = raw_data.sport_type
    surface_type: str = raw_data.surface_type
    is_active: int = raw_data.is_active

    record_to_be_added = {
        "name": name,
        "is_active": is_active,
        "sport_type": sport_type,
        "facility_id": facility_id,
        "surface_type": surface_type,
    }
    new_courts = models.Courts(**record_to_be_added)
    db.add(new_courts)
    db.commit()
    # db.refresh(new_courts)
    courts_inserted_record = new_courts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courts_inserted_record": courts_inserted_record},
    }
    return res


async def put_courts_id(db: Session, raw_data: schemas.PutCourtsId):
    id: int = raw_data.id
    facility_id: int = raw_data.facility_id
    name: str = raw_data.name
    sport_type: str = raw_data.sport_type
    surface_type: str = raw_data.surface_type
    is_active: int = raw_data.is_active

    query = db.query(models.Courts)
    query = query.filter(and_(models.Courts.id == id))
    courts_edited_record = query.first()

    if courts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_active": is_active,
            "sport_type": sport_type,
            "facility_id": facility_id,
            "surface_type": surface_type,
        }.items():
            setattr(courts_edited_record, key, value)

        db.commit()

        # db.refresh(courts_edited_record)

        courts_edited_record = (
            courts_edited_record.to_dict()
            if hasattr(courts_edited_record, "to_dict")
            else vars(courts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courts_edited_record": courts_edited_record},
    }
    return res


async def delete_courts_id(db: Session, id: int):

    query = db.query(models.Courts)
    query = query.filter(and_(models.Courts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courts_deleted = record_to_delete.to_dict()
    else:
        courts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courts_deleted": courts_deleted},
    }
    return res


async def get_users(db: Session):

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


async def get_users_id(db: Session, id: int):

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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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


async def get_courts(db: Session):

    query = db.query(models.Courts)

    courts_all = query.all()
    courts_all = (
        [new_data.to_dict() for new_data in courts_all] if courts_all else courts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courts_all": courts_all},
    }
    return res


async def get_facilities(db: Session):

    query = db.query(models.Facilities)

    facilities_all = query.all()
    facilities_all = (
        [new_data.to_dict() for new_data in facilities_all]
        if facilities_all
        else facilities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_all": facilities_all},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res
