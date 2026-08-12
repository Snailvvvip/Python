import re

text = 'aaa```json {"age":18} ``` bbb'
fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", text, re.IGNORECASE)
print(fence_match.group(1).strip())
