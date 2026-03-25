from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class New(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None


class ReadNew(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Bbbytbtybty(BaseModel):
    email: Optional[str]=None


class ReadBbbytbtybty(BaseModel):
    email: Optional[str]=None
    class Config:
        from_attributes = True


class Ryvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf(BaseModel):
    pass


class ReadRyvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf(BaseModel):
    class Config:
        from_attributes = True




class PostNew(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutNewId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNewIdQueryParams(BaseModel):
    """Query parameter validation for get_new_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewIdQueryParams(BaseModel):
    """Query parameter validation for delete_new_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
