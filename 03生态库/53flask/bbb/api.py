# 导入Blueprint类和jsonify函数
from flask import Blueprint, jsonify

# 创建API Blueprint
# url_prefix='/api'表示所有路由都会添加'/api'前缀
api_bp = Blueprint("api", __name__, url_prefix="/api")

# 模拟用户数据
users = [
    {"id": 1, "name": "张三", "email": "zhangsan@example.com"},
    {"id": 2, "name": "李四", "email": "lisi@example.com"},
]


# 定义获取所有用户的API
# 实际URL是 /api/users
@api_bp.route("/users", methods=["GET"])
def get_users():
    # 返回JSON格式的用户列表
    return jsonify(users)


# 定义获取单个用户的API
# 实际URL是 /api/users/<user_id>
@api_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    # 根据ID查找用户
    user = next((u for u in users if u["id"] == user_id), None)

    # 如果用户不存在，返回404
    if user is None:
        return jsonify({"error": "用户未找到"}), 404

    # 返回用户信息
    return jsonify(user)
