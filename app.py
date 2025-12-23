from flask import Flask
from models import db
from flask_migrate import Migrate

# import blueprints
from routes.public import public_bp
from routes.admin_routes import admin_bp
from routes.api_routes import api_bp

app = Flask(__name__)
app.secret_key = "super-secret-key"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flask.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = "admin-secret-key"

db.init_app(app)
migrate = Migrate(app, db)

# Register blueprints
app.register_blueprint(public_bp)
app.register_blueprint(admin_bp)

app.register_blueprint(api_bp)

if __name__ == "__main__":
    app.run(debug=True)
