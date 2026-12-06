def register_routes(app):
    from routes.gallery import gallery_bp
    from routes.memories import memories_bp
    from routes.auth import auth_bp
    from routes.admin import admin_bp
    app.register_blueprint(gallery_bp)
    app.register_blueprint(memories_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
