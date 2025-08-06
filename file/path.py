import os
from pathlib import Path

from common.exception import RequiredFile
from common.file.schema import LocalFile


class PathUtils:
    @staticmethod
    def get_files_in_directory(directory: str) -> list[LocalFile]:
        directory_path = Path(directory)
        if not directory_path.exists() or not directory_path.is_dir():
            raise RequiredFile(
                f"Directory does not exist or is not a directory: {directory}"
            )

        # Collect all file paths in the directory
        file_paths = []
        for root, _, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                file_paths.append(
                    LocalFile(file_name=file, file_directory=root, file_path=file_path)
                )

        return file_paths
