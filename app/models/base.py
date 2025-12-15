"""
Enhanced Base Models with Sync Support
Combines your clean models with offline-first features
"""
from sqlalchemy import Column, DateTime, Boolean, String, TypeDecorator, CHAR, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB as PG_JSONB
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
import uuid
import json
from datetime import datetime
import pytz

Base = declarative_base()


class GUID(TypeDecorator):
    """
    Platform-independent GUID type.
    Uses PostgreSQL's UUID type, otherwise uses CHAR(36), storing as stringified hex values.
    """
    impl = CHAR
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(PG_UUID())
        else:
            return dialect.type_descriptor(CHAR(36))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        elif dialect.name == 'postgresql':
            return str(value)
        else:
            if not isinstance(value, uuid.UUID):
                return str(uuid.UUID(value))
            else:
                return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        else:
            if not isinstance(value, uuid.UUID):
                return uuid.UUID(value)
            return value


class JSONB(TypeDecorator):
    """
    Platform-independent JSONB type.
    Uses PostgreSQL's JSONB type, otherwise uses Text with JSON serialization.
    """
    impl = Text
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(PG_JSONB())
        else:
            return dialect.type_descriptor(Text())

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        if dialect.name == 'postgresql':
            return value
        else:
            return json.dumps(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        if dialect.name == 'postgresql':
            return value
        else:
            return json.loads(value) if value else None


class TimestampMixin:
    """Mixin for created_at and updated_at timestamps (Jakarta timezone)"""
    created_at = Column(
        DateTime(timezone=True), 
        default=lambda: datetime.now(pytz.timezone('Asia/Jakarta')),
        nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True), 
        default=lambda: datetime.now(pytz.timezone('Asia/Jakarta')),
        onupdate=lambda: datetime.now(pytz.timezone('Asia/Jakarta')),
        nullable=False
    )


class SoftDeleteMixin:
    """Mixin for soft delete functionality"""
    is_deleted = Column(Boolean, nullable=False, default=False)
    deleted_at = Column(DateTime(timezone=True))


class SyncMixin:
    """Mixin for sync tracking"""
    sync_status = Column(
        String(20), 
        nullable=False, 
        default='PENDING'
    )  # PENDING, SYNCED, CONFLICT, FAILED
    
    last_synced_at = Column(DateTime(timezone=True))
    sync_version = Column(String(50))  # For conflict resolution


class BaseModel(TimestampMixin, SoftDeleteMixin, SyncMixin):
    """
    Complete base model with all features
    Use this as base for all models that need sync
    """
    pass


class BaseModelNoSync(TimestampMixin, SoftDeleteMixin):
    """
    Base model without sync (for local-only tables)
    Use for: sync_queue, sync_log, etc.
    """
    pass
