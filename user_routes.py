from flask import Blueprint
from app.controllers.user_controllers import get_users,get_user_byID,add_user,delete_user,update_user

user_bp=Blueprint('users', __name__)
user_bp.route('/', methods=['GET'])(get_users)
user_bp.route('/<id>', methods=["GET"])(get_user_byID)
user_bp.route('/', methods=['POST'])(add_user)
user_bp.route('/<id>', methods=["PUT"])(update_user)
user_bp.route('/<id>', methods=["DELETE"])(delete_user)


