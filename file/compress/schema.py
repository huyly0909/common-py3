from pydantic import BaseModel


class ArchiveFile(BaseModel):
    filename: str
    codec: str = "tar.gz+base64"

    content: str  # base-64 string
    count: int  # number of files in the archive
