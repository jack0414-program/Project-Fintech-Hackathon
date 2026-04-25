from flask import Flask
from flask_cors import CORS
from config import Config
from database import init_db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    CORS(app, supports_credentials=True, origins=['http://localhost:8000', 'http://127.0.0.1:8000', app.config['CLIENT_URL']])
    
    # Initialize database
    init_db()
    
    # Register blueprints
    from routes.auth import auth_bp
    from routes.transactions import transactions_bp
    from routes.goals import goals_bp
    from routes.profile import profile_bp
    from routes.chat import chat_bp
    from routes.analytics import analytics_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(transactions_bp, url_prefix='/api/transactions')
    app.register_blueprint(goals_bp, url_prefix='/api/goals')
    app.register_blueprint(profile_bp, url_prefix='/api/profile')
    app.register_blueprint(chat_bp, url_prefix='/api/chat')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    
    @app.route('/api/health')
    def health():
        return {'status': 'ok'}
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
