class TimeMap:
    def __init__(self):
        self.hash = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hash:
            self.hash[key] = []
        self.hash[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hash:
            return ""

        res = ""
        
        for ts, val in reversed(self.hash[key]):
            if ts <= timestamp:
                res = val
                break

        return res