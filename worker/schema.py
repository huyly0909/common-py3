from pydantic import BaseModel


class WorkerHealth(BaseModel):
    worker_name: str
    python_version: str
    timestamp: float
    health_status: str  # "healthy", "busy", "error"
    cpu_cores: int
    cpu_percent: float
    memory_total: int  # in bytes
    memory_used: int  # in bytes
    memory_percent: float
    disk_total: int  # in bytes
    disk_used: int  # in bytes
    disk_percent: float
    is_busy: bool
    processing_tasks: list[str]  # list of task IDs currently processing
    hostname: str
