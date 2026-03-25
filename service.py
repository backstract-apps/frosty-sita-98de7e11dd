from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_new(request: Request, db: Session):

    query = db.query(models.New)

    new_all = query.all()
    new_all = [new_data.to_dict() for new_data in new_all] if new_all else new_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_all": new_all},
    }
    return res


async def get_new_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))

    new_one = query.first()

    new_one = (
        (new_one.to_dict() if hasattr(new_one, "to_dict") else vars(new_one))
        if new_one
        else new_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_one": new_one},
    }
    return res


async def post_new(
    request: Request,
    db: Session,
    raw_data: schemas.PostNew,
):
    name: str = raw_data.name
    address: str = raw_data.address

    record_to_be_added = {"name": name, "address": address}
    new_new = models.New(**record_to_be_added)
    db.add(new_new)
    db.commit()
    db.refresh(new_new)
    new_inserted_record = new_new.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_inserted_record": new_inserted_record},
    }
    return res


async def put_new_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNewId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))
    new_edited_record = query.first()

    if new_edited_record:
        for key, value in {"id": id, "name": name, "address": address}.items():
            setattr(new_edited_record, key, value)

        db.commit()

        db.refresh(new_edited_record)

        new_edited_record = (
            new_edited_record.to_dict()
            if hasattr(new_edited_record, "to_dict")
            else vars(new_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_edited_record": new_edited_record},
    }
    return res


async def delete_new_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        new_deleted = record_to_delete.to_dict()
    else:
        new_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_deleted": new_deleted},
    }
    return res
