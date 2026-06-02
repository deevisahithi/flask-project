from flask import Blueprint
from app.controllers.product_controllers import (
    get_products,
    get_product_byID,
    add_product,
    delete_product,
    update_product
)

product_bp = Blueprint('products', __name__)

product_bp.route('/', methods=['GET'])(get_products)
product_bp.route('/<id>', methods=["GET"])(get_product_byID)
product_bp.route('/', methods=['POST'])(add_product)
product_bp.route('/<id>', methods=["PUT"])(update_product)
product_bp.route('/<id>', methods=["DELETE"])(delete_product)