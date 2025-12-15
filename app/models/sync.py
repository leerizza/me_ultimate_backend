"""
Sync Queue and Logging Models
For tracking offline changes and sync status
"""
from sqlalchemy import Column, String, ForeignKey, DateTime, Integer, Text, Boolean
from app.models.base import GUID, JSONB
from sqlalchemy.sql import func
import uuid

from app.models.base import Base, BaseModelNoSync
from app.models.enums import SyncStatus, SyncPriority, SyncOperation


class SyncQueue(Base, BaseModelNoSync):
    """
    Queue of changes to be synced to Supabase
    Local-only table (not synced itself)
    """
    __tablename__ = "sync_queue"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    
    # What to sync
    table_name = Column(String(100), nullable=False, index=True)
    record_id = Column(GUID, nullable=False, index=True)
    operation = Column(String(20), nullable=False)  # INSERT, UPDATE, DELETE
    
    # Sync metadata
    outlet_id = Column(GUID, nullable=False)
    status = Column(String(20), nullable=False, default=SyncStatus.PENDING.value, index=True)
    priority = Column(String(20), nullable=False, default=SyncPriority.NORMAL.value)
    
    # Data snapshot
    data_snapshot = Column(JSONB)  # Current data to sync
    
    # Tracking
    retry_count = Column(Integer, nullable=False, default=0)
    last_attempt_at = Column(DateTime(timezone=True))
    error_message = Column(Text)
    
    # Timestamps (inherited from BaseModelNoSync)
    
    def __repr__(self):
        return f"<SyncQueue {self.table_name}:{self.record_id} ({self.status})>"


class SyncLog(Base):
    """
    History of sync operations
    Local-only table for debugging
    """
    __tablename__ = "sync_log"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    
    # Reference to sync queue
    sync_queue_id = Column(GUID, ForeignKey('sync_queue.id'))
    
    # What was synced
    table_name = Column(String(100), nullable=False)
    record_id = Column(GUID, nullable=False)
    operation = Column(String(20), nullable=False)
    
    # Result
    status = Column(String(20), nullable=False)  # SUCCESS, FAILED, CONFLICT
    success = Column(Boolean, nullable=False, default=False)
    
    # Details
    request_payload = Column(JSONB)
    response_payload = Column(JSONB)
    error_message = Column(Text)
    
    # Performance
    duration_ms = Column(Integer)
    
    # Timestamp
    synced_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<SyncLog {self.table_name}:{self.record_id} ({self.status})>"


class SyncConflict(Base):
    """
    Conflicts detected during sync
    Requires manual resolution
    """
    __tablename__ = "sync_conflicts"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    
    # Conflict details
    table_name = Column(String(100), nullable=False)
    record_id = Column(GUID, nullable=False)
    
    # Versions
    local_version = Column(JSONB, nullable=False)
    remote_version = Column(JSONB, nullable=False)
    
    # Resolution
    resolved = Column(Boolean, nullable=False, default=False)
    resolved_at = Column(DateTime(timezone=True))
    resolved_by = Column(GUID, ForeignKey('users.id'))
    resolution_strategy = Column(String(50))  # LOCAL_WINS, REMOTE_WINS, MERGE
    
    # Metadata
    detected_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    conflict_type = Column(String(50))  # UPDATE_UPDATE, DELETE_UPDATE, etc.
    
    def __repr__(self):
        return f"<SyncConflict {self.table_name}:{self.record_id} ({'Resolved' if self.resolved else 'Pending'})>"


class SyncSession(Base):
    """
    Track sync sessions for monitoring
    """
    __tablename__ = "sync_sessions"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    
    # Session info
    outlet_id = Column(GUID, nullable=False)
    started_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    completed_at = Column(DateTime(timezone=True))
    
    # Stats
    total_records = Column(Integer, nullable=False, default=0)
    synced_count = Column(Integer, nullable=False, default=0)
    failed_count = Column(Integer, nullable=False, default=0)
    conflict_count = Column(Integer, nullable=False, default=0)
    
    # Status
    status = Column(String(20), nullable=False, default='IN_PROGRESS')  # IN_PROGRESS, COMPLETED, FAILED
    error_message = Column(Text)
    
    # Performance
    duration_seconds = Column(Integer)
    
    def __repr__(self):
        return f"<SyncSession {self.started_at} ({self.status})>"
