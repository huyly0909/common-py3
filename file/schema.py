from pydantic import BaseModel


class LocalFile(BaseModel):
    file_name: str
    file_directory: str
    file_path: str
