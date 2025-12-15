"""
Sync Management schemas - NEW for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime
from uuid import UUID


class SyncRequest(BaseModel):
    sync_type: str  # FULL/DELTA/MASTER_ONLY/OPNAME_SYNC
    tables: Optional[List[str]] = None  # Specific tables to sync


class SyncResponse(BaseModel):
    sync_id: UUID
    status: str  # STARTED/COMPLETED/FAILED
    sync_type: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    records_sent: int = 0
    records_received: int = 0
    errors: Optional[List[str]] = None


class SyncStatusResponse(BaseModel):
    is_syncing: bool
    last_sync_at: Optional[datetime] = None
    last_sync_status: Optional[str] = None
    pending_records: int = 0
    pending_by_table: Dict[str, int] = {}
    cloud_connection: bool = False


class SyncLogResponse(BaseModel):
    id: UUID
    outlet_id: UUID
    sync_type: str
    direction: str  # UP/DOWN/BIDIRECTIONAL
    status: str
    records_sent: int
    records_received: int
    started_at: datetime
    completed_at: Optional[datetime] = None
    errors_json: Optional[Dict] = None
    
    class Config:
        from_attributes = True


class ConflictResponse(BaseModel):
    id: UUID
    table_name: str
    record_id: UUID
    conflict_type: str
    local_data: Dict
    remote_data: Dict
    detected_at: datetime
    
    class Config:
        from_attributes = True


class ResolveConflictRequest(BaseModel):
    conflict_id: UUID
    resolution_strategy: str  # LOCAL_WINS/REMOTE_WINS/MERGE/MANUAL
    resolved_data: Optional[Dict] = None
