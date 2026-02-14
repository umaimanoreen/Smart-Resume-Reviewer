from flask import Flask
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Secret key for sessions
    app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

    # Import routes
    from .routes import main
    app.register_blueprint(main)

    return app
