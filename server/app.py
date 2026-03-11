from flask import Flask
from db import close_db, init_db
from items import items_bp

app = Flask(__name__)
app.teardown_appcontext(close_db)
app.register_blueprint(items_bp)

with app.app_context():
    init_db()
