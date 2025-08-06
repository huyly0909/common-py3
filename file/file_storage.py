import os
from typing import Iterable

from common.exception import InvalidFile, RequiredFile
from common.file.schema import LocalFile
from common.utils.sio import IOUtils
from werkzeug.datastructures import FileStorage


class FileStorageUtils:
    @staticmethod
    def write_file(file_path: str, file: FileStorage):
        IOUtils.ensure_directory(file_path)
        file.save(file_path)

    @staticmethod
    def write_files(
        file_directory: str,
        files: dict[str, FileStorage],
        required_files: Iterable[str] = None,
    ) -> dict[str, LocalFile]:
        """
        Args:
            file_directory:
            files:
            required_files:

        Returns: dictionary
        - key: file key
        - value: file directory
        """
        if required_files is not None:
            missing_files = [k for k in required_files if not files.get(k)]
            if missing_files:
                raise RequiredFile(f"Missing {', '.join(missing_files)}")

        items: dict[str:LocalFile] = {}

        for file_key, file_storage in files.items():
            file_name = file_storage.filename
            file_path = os.path.join(file_directory, file_name)
            items[file_key] = LocalFile(
                file_name=file_name, file_directory=file_directory, file_path=file_path
            )
            FileStorageUtils.write_file(file_path, file_storage)

        return items

    @staticmethod
    def extract_filename_and_content(
        files: dict[str, FileStorage], file_key: str = "file", *, extension: str = None
    ) -> tuple[str, bytes]:
        _file: FileStorage = files.get(file_key)

        if extension is not None:
            if not extension.startswith("."):
                extension = f".{extension}"

            if not _file.filename.endswith(extension):
                raise InvalidFile(f"Only allow `{extension}` file")
            if not _file:
                raise RequiredFile(f"Only allow `{extension}` file")

        filename = _file.filename
        file_content = _file.read()
        return filename, file_content
