from abc import ABC, abstractmethod
from typing import List, Optional, Tuple, Union

from common.file.compress.schema import ArchiveFile
from common.file.schema import LocalFile


class Compressor(ABC):
    @staticmethod
    @abstractmethod
    def compress(
        *,
        paths: Optional[List[str]] = None,
        directory: Optional[str] = None,
        files: Optional[List[Tuple[str, bytes]]] = None,
        archive_name: str = "archive"
    ) -> ArchiveFile:
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def extract(
        *,
        archive_bytes: Union[str, bytes, None] = None,
        archive_path: Optional[str] = None,
        save_dir: str,
        return_local_files: bool = False
    ) -> Optional[list[LocalFile]]:
        raise NotImplementedError
