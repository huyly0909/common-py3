import base64
import io
import os
import zipfile
from typing import List, Optional, Tuple, Union

from common.exception import RequiredFile
from common.file.compress.compressor import Compressor
from common.file.compress.schema import ArchiveFile
from common.file.schema import LocalFile
from common.utils.list import ListUtils


class ZipCompressor(Compressor):
    @staticmethod
    def compress(
        *,
        paths: Optional[List[str]] = None,
        directory: Optional[str] = None,
        files: Optional[List[Tuple[str, bytes]]] = None,
        archive_name: str = "archive",
        start: str = None,
        ignore_files: list[str] = None,
    ) -> ArchiveFile:
        if not paths and not files and not directory:
            raise RequiredFile(
                "Provide at least one of 'paths', 'files' or 'directory'"
            )
        if paths:
            raise NotImplementedError("Paths are not supported for zip compression")
        if files:
            raise NotImplementedError("Files are not supported for zip compression")

        memory_zip_file = io.BytesIO()

        with zipfile.ZipFile(memory_zip_file, "w", zipfile.ZIP_DEFLATED) as zipf:
            for dirpath, _, filenames in os.walk(directory):
                for filename in filenames:
                    if not ignore_files or ListUtils.not_endswith(
                        filename, ignore_files
                    ):
                        full_file_path = os.path.join(dirpath, filename)
                        relative_path = os.path.relpath(full_file_path, directory)
                        zipf.write(
                            filename=full_file_path,
                            arcname=(
                                os.path.join(start, relative_path)
                                if start
                                else relative_path
                            ),
                        )

        encoded = base64.b64encode(memory_zip_file.getvalue()).decode()
        return ArchiveFile(
            filename=f"{archive_name}.zip",
            content=encoded,
            count=len(memory_zip_file.getvalue()),
        )

    @staticmethod
    def extract(
        *,
        archive_bytes: Union[str, bytes, None] = None,
        archive_path: Optional[str] = None,
        save_dir: str,
        return_local_files: bool = False,
    ) -> Optional[list[LocalFile]]:
        raise NotImplementedError("Zip compression does not support extraction")
