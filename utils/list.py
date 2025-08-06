from typing import Iterable


class ListUtils:
    @staticmethod
    def endswith(inp: str, lst: Iterable[str]) -> bool:
        for v in lst:
            if v.endswith(inp):
                return True
        return False

    @staticmethod
    def not_endswith(inp: str, lst: Iterable[str]) -> bool:
        return not ListUtils.endswith(inp, lst)
