import base64
import io
import os
import tarfile
from pathlib import Path
from typing import List, Optional, Tuple, Union

from common.exception import RequiredFile
from common.file.compress.compressor import Compressor
from common.file.compress.schema import ArchiveFile
from common.file.path import PathUtils
from common.file.schema import LocalFile
from common.utils.string import StringFormatUtils
from loguru import logger


class TarGzCompressor(Compressor):
    @staticmethod
    def _get_size(buf: io.BytesIO) -> str:
        return StringFormatUtils.file_size_format(buf.getbuffer().nbytes)

    @staticmethod
    def compress(
        *,
        paths: Optional[List[str]] = None,
        directory: Optional[str] = None,
        files: Optional[List[Tuple[str, bytes]]] = None,
        archive_name: str = "archive",
        log_prefix: str = "",
    ) -> ArchiveFile:
        """
        Build a tar.gz archive in memory from disk paths and/or in-memory byte blobs.

        Parameters
        ----------
        paths: List of file paths on disk to include.
        files: List of tuples ``(filename, data_bytes)`` for in-memory content.
        archive_name: Name to store in the result (does **not** touch the filesystem).
        directory: Directory to compress.
        log_prefix: Prefix for logging messages.


        Returns
        -------
        ArchiveFile
            Pydantic model ready to push through Redis.
        """
        if not paths and not files and not directory:
            raise RequiredFile(
                "Provide at least one of 'paths', 'files' or 'directory'"
            )

        file_paths = []
        if directory:
            file_paths_in_directory = PathUtils.get_files_in_directory(directory)
            if not file_paths_in_directory:
                raise RequiredFile(f"No files found in directory: {directory}")
            file_paths.extend([Path(p.file_path) for p in file_paths_in_directory])

        if paths:
            file_paths.extend([Path(p) for p in paths])

        buf = io.BytesIO()

        # Build tar.gz archive entirely in RAM
        with tarfile.open(fileobj=buf, mode="w:gz") as tar:
            # Add disk files
            if file_paths:
                for p in file_paths:
                    arcname = os.path.relpath(p, directory) if directory else p.name
                    tar.add(p, arcname=arcname)

            # Add in-memory files
            if files:
                for name, data in files:
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    tar.addfile(info, io.BytesIO(data))

            logger.info(
                f"[{log_prefix}] Created archive {archive_name}, "
                f"{len(file_paths) if file_paths else 0} paths, "
                f"{len(files) if files else 0} files, "
                f"Archive size: {TarGzCompressor._get_size(buf)}"
            )

        # Prepare output
        encoded = base64.b64encode(buf.getvalue()).decode()
        total = (len(paths) if paths else 0) + (len(files) if files else 0)

        return ArchiveFile(
            filename=f"{archive_name}.tar.gz",
            content=encoded,
            count=total,
        )

    @staticmethod
    def extract_tar_gz(
        archive: ArchiveFile,
        save_dir: str,
        log_prefix: str = "",
        return_local_files: bool = True,
    ) -> Optional[list[LocalFile]]:
        return TarGzCompressor.extract(
            archive_bytes=archive.content,
            archive_path=None,
            save_dir=save_dir,
            return_local_files=return_local_files,
            log_prefix=log_prefix,
            codec=archive.codec,
        )

    @staticmethod
    def extract(
        *,
        archive_bytes: Union[str, bytes, None] = None,
        archive_path: Optional[str] = None,
        save_dir: str,
        return_local_files: bool = True,
        log_prefix: str = "",
        codec: str = "tar.gz+base64",
    ) -> Optional[list[LocalFile]]:
        """
        Extract a tar.gz archive from base64-encoded bytes and save to the specified directory.
        :param archive_bytes: archive bytes in string or bytes
        :param archive_path: archive path
        :param codec: codec used for the archive, expected "tar.gz+base64"
        :param save_dir: directory to save the extracted files
        :param log_prefix: prefix for logging messages
        :param return_local_files: return local files
        :return:
        """
        prefix = f"[{log_prefix}] " if log_prefix else ""
        if codec != "tar.gz+base64":
            logger.error(f"{prefix}Unknown codec, skipping")
            return

        if archive_bytes is None and archive_path is None:
            raise RequiredFile("archive_bytes or archive_path is required")

        decoded_archive = base64.b64decode(
            archive_bytes.decode("utf-8")
            if isinstance(archive_bytes, bytes)
            else archive_bytes
        )

        archive_buf = io.BytesIO(decoded_archive)
        logger.info(
            f"{log_prefix}Archive size: {TarGzCompressor._get_size(archive_buf)}"
        )
        # ── unpack ────────────────────────────────────────────────────────
        with tarfile.open(fileobj=archive_buf, mode="r:gz") as tar:
            tar.extractall(path=save_dir)
            logger.info(f"{log_prefix}Restored files to {save_dir}")

            if return_local_files:
                return [
                    LocalFile(
                        file_name=file.name,
                        file_directory=save_dir,
                        file_path=os.path.join(save_dir, file.name),
                    )
                    for file in tar.getmembers()
                ]
        return None
