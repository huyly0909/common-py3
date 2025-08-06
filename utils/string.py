from typing import Union


class StringFormatUtils:
    @staticmethod
    def money_format(value: float) -> str:
        return f"{value:,.2f}"

    @staticmethod
    def percentage_format(value: float) -> str:
        return f"{value:.2%}"

    @staticmethod
    def file_size_format(value: Union[float, int]) -> str:
        if value < 1024:
            return f"{value} B"
        elif value < 1024**2:
            return f"{value / 1024:.2f} KB"
        elif value < 1024**3:
            return f"{value / (1024 ** 2):.2f} MB"
        else:
            return f"{value / (1024 ** 3):.2f} GB"
