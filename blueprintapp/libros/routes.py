from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.libros.models import Libro
from blueprintapp.autores.models import Autor

bp_libro = Blueprint('bp_libro', __name__, template_folder='templates')

@bp_libro.route("/")
def index():
    libros = Libro.query.all()
    return render_template('libro/index.html', libros=libros)

@bp_libro.route("/create", methods=['GET', 'POST'])
def create():
    autores = Autor.query.all()
    if request.method == 'GET':
        return render_template('libro/create.html', autores=autores)
    elif request.method == 'POST':
        titulo = request.form.get('titulo')
        anio = request.form.get('anio')
        autor_id = request.form.get('autor_id')
        libro = Libro(titulo=titulo, anio=anio, autor_id=autor_id)
        db.session.add(libro)
        db.session.commit()
        return redirect(url_for('bp_libro.index'))

@bp_libro.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    libro = Libro.query.get_or_404(id)
    autores = Autor.query.all()
    if request.method == 'GET':
        return render_template('libro/edit.html', libro=libro, autores=autores)
    elif request.method == 'POST':
        libro.titulo = request.form.get('titulo')
        libro.anio = request.form.get('anio')
        libro.autor_id = request.form.get('autor_id')
        db.session.commit()
        return redirect(url_for('bp_libro.index'))

@bp_libro.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    libro = Libro.query.get_or_404(id)
    db.session.delete(libro)
    db.session.commit()
    return redirect(url_for('bp_libro.index'))