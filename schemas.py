from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ContactMessages(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    sender_name: str
    sender_email: str
    message: str
    is_read: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None


class ReadContactMessages(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    sender_name: str
    sender_email: str
    message: str
    is_read: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OwnerSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notification_email: str
    updated_at_dt: Optional[Any]=None


class ReadOwnerSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notification_email: str
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    headline: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    background_url: Optional[str]=None
    booking_embed_code: Optional[str]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    headline: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    background_url: Optional[str]=None
    booking_embed_code: Optional[str]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SocialLinks(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    platform: str
    url: str
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSocialLinks(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    platform: str
    url: str
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostContactMessages(BaseModel):
    profile_id: Optional[int]=None
    sender_name: str = Field(..., max_length=100)
    sender_email: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Optional[int]=None
    sender_name: str = Field(..., max_length=100)
    sender_email: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOwnerSettings(BaseModel):
    user_id: Optional[int]=None
    notification_email: str = Field(..., max_length=255)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOwnerSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    notification_email: str = Field(..., max_length=255)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    name: str = Field(..., max_length=100)
    headline: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    background_url: Optional[str]=None
    booking_embed_code: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    headline: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    background_url: Optional[str]=None
    booking_embed_code: Optional[str]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSocialLinks(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    platform: str = Field(..., max_length=50)
    url: str = Field(..., max_length=100)
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSocialLinksId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Optional[Union[int, float]]=None
    platform: str = Field(..., max_length=50)
    url: str = Field(..., max_length=100)
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOwnerSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_owner_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSocialLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_social_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSocialLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_social_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOwnerSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_owner_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
