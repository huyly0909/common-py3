import os


class IOUtils:
    @staticmethod
    def ensure_directory(file_path: str) -> str:
        """
        Ensure that the directory path for the given file exists.

        Args:
            file_path (str): The full file path.

        Returns:
            str: The directory path created or verified.
        """
        # Extract the directory path by ignoring the file name
        directory = os.path.dirname(file_path)

        # Create the directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)

        return directory
