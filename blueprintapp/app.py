from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_biblioteca.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    migrate = Migrate(app, db)

    # Importar modelos para que Migrate los detecte
    from blueprintapp.autores.models import Autor
    from blueprintapp.libros.models import Libro

    # Registrar blueprints
    from blueprintapp.core.routes import bp_core
    from blueprintapp.autores.routes import bp_autor
    from blueprintapp.libros.routes import bp_libro

    app.register_blueprint(bp_core)
    app.register_blueprint(bp_autor, url_prefix='/autores')
    app.register_blueprint(bp_libro, url_prefix='/libros')

    return app