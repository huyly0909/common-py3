import time
from enum import Enum
from typing import Any, Optional

from common.file.compress.schema import ArchiveFile
from pydantic import BaseModel


class TaskType(str, Enum):
    RADIANCE = "radiance"
    EPLUS = "eplus"
    HEM = "hem"
    PHPP = "phpp"
    SAP10 = "sap10"
    SBEM = "sbem"
    UVALUE = "uvalue"


class TaskRunType(str, Enum):
    SYNC = "sync"
    ASYNC = "async"
    DSS = "dss"


class JobStatus(str, Enum):
    SUCCESS = "success"
    FAILED = "failed"
    IN_PROGRESS = "in_progress"


class TaskData(BaseModel):
    payload: Optional[dict[str, Any]] = None
    archive: Optional[ArchiveFile] = None


class TaskInfo(BaseModel):
    id: str
    type: TaskType
    version: int = 1
    response_url: Optional[str] = None


class Job(BaseModel):
    id: str
    task_info: TaskInfo
    task_data: Optional[TaskData] = None
    max_attempts: int = 3
    attempt: int = 0
    ts: float = time.time()
    ts_retry: Optional[float] = None
    status: JobStatus = JobStatus.IN_PROGRESS


class JobResult(Job):
    ts_done: float = time.time()
    error: Optional[str] = None

    @classmethod
    def of(
        cls,
        *,
        job: Job,
        data: Optional[TaskData] = None,
        error: Optional[str] = None,
        status: Optional[JobStatus] = None
    ) -> "JobResult":
        if not status:
            if error:
                status = JobStatus.FAILED
            else:
                if data:
                    status = JobStatus.SUCCESS
                else:
                    status = JobStatus.IN_PROGRESS
        base_job = job.model_dump(exclude={"task_data", "status"})
        return cls(
            **base_job, task_data=data, ts_done=time.time(), error=error, status=status
        )
