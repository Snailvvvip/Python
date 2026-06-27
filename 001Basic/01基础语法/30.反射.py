"""
class Settings:
    def __init__(self) -> None:
        self.host = "localhost"
        self.port = 8080


cfg = Settings()
print(cfg.host)
print(cfg.port)

print(getattr(cfg, "host"))
print(getattr(cfg, "timeout", 30))
print(getattr(cfg, "debug", False))

setattr(cfg, "debug", True)
print(getattr(cfg, "debug", False))



class UserService:
    def list_users(self):
        return [{"name": "Alice"}, {"name": "Bob"}]

    def create_user(self, name: str):
        return {"name": name}


user_service = UserService()
action = "list_users"
if hasattr(user_service, action):
    fn = getattr(user_service, action)
    if callable(fn):
        result = fn()
        print(result)


class User:
    def __init__(self, name, email, status):
        self.name = name
        self.email = email
        self.status = status


user = User("Alice", "alice@example.com", "active")
results = {}
names = ["name", "email", "status"]
for field in names:
    value = getattr(user, field, None)
    results[field] = value
print(results)


import importlib

module = importlib.import_module("myapp.models.User")
User = getattr(module, "User")
user = User()
print(user, type(user))



class User:
    def __init__(self, name, email, status):
        self.name = name
        self.email = email
        self.status = status


user = User("Alice", "alice@example.com", "active")
print(type(user))  # typeof <class '__main__.User'>
print(isinstance(user, User))  # isinstanceof True
print(dir(user))#['__class__', '__dict__','email', 'name', 'status']
print(vars(user))#{'name': 'Alice', 'email': 'alice@example.com', 'status': 'active'}
"""


class Config:
    def __init__(self, data: dict):
        self._data = data

    def __getattr__(self, name: str):
        if name in self._data:
            return self._data[name]
        raise AttributeError(name)


config = Config({"host": "localhost", "port": 3306})
# print(config._data["host"])
# print(config._data["port"])
print(config.host)
print(config.port)
# print(config.debug)
print(vars(config))
