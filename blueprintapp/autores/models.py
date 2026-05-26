from blueprintapp.app import db

class Autor(db.Model):
    __tablename__ = 'autores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100), nullable=False)
    libros = db.relationship('Libro', backref='autor', lazy=True)

    def __repr__(self):
        return f'<Autor {self.nombre}>'