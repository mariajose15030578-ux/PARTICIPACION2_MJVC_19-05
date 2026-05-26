from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.autores.models import Autor

bp_autor = Blueprint('bp_autor', __name__, template_folder='templates')

@bp_autor.route("/")
def index():
    autores = Autor.query.all()
    return render_template('autor/index.html', autores=autores)

@bp_autor.route("/create", methods=['GET', 'POST'])
def create():
    if request.method == 'GET':
        return render_template('autor/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        nacionalidad = request.form.get('nacionalidad')
        autor = Autor(nombre=nombre, nacionalidad=nacionalidad)
        db.session.add(autor)
        db.session.commit()
        return redirect(url_for('bp_autor.index'))

@bp_autor.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    autor = Autor.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('autor/edit.html', autor=autor)
    elif request.method == 'POST':
        autor.nombre = request.form.get('nombre')
        autor.nacionalidad = request.form.get('nacionalidad')
        db.session.commit()
        return redirect(url_for('bp_autor.index'))

@bp_autor.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    autor = Autor.query.get_or_404(id)
    db.session.delete(autor)
    db.session.commit()
    return redirect(url_for('bp_autor.index'))