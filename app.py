from flask import Flask
from database.db import get_db, init_db, seed_db

app = Flask(__name__)

if __name__ == "__main__":
    with app.app_context():
        init_db()
        seed_db()
    app.run(debug=True)