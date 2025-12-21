from flask_sqlalchemy import SQLAlchemy

# Create a single db instance
db = SQLAlchemy()

# Import your models here
from .contact import Contact
# from .user import User
# from .product import Product
from .admin import Admin
