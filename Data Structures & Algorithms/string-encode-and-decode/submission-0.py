import json
import base64

class Solution:

    def encode(self, strs: List[str]) -> str:
        json_bytes = json.dumps(strs).encode("utf-8")
        b64_str = base64.b64encode(json_bytes).decode("utf-8")
        return b64_str

    def decode(self, s: str) -> List[str]:
        decoded_json = base64.b64decode(s).decode("utf-8")
        restored_list = json.loads(decoded_json)
        return restored_list