from flask import Flask
from routes.main_routes import main
from database.database import create_tables

app = Flask(__name__)

# Kreiranje baze i tabela
create_tables()

app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True)
