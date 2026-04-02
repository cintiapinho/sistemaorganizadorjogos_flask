from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Genero, Jogo, Lista

bp = Blueprint('main', __name__)

# Rotas para Gêneros
@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/generos')
def listar_generos():
    generos = Genero.query.all()
    return render_template('generos.html', generos=generos)

@bp.route('/generos/novo', methods=['GET', 'POST'])
def novo_genero():
    if request.method == 'POST':
        nome = request.form['nome']
        genero = Genero(nome=nome)
        db.session.add(genero)
        db.session.commit()
        flash('Gênero criado com sucesso!')
        return redirect(url_for('main.listar_generos'))
    return render_template('novo_genero.html')

@bp.route('/generos/<int:id>/editar', methods=['GET', 'POST'])
def editar_genero(id):
    genero = Genero.query.get_or_404(id)
    if request.method == 'POST':
        genero.nome = request.form['nome']
        db.session.commit()
        flash('Gênero atualizado!')
        return redirect(url_for('main.listar_generos'))
    return render_template('editar_genero.html', genero=genero)

@bp.route('/generos/<int:id>/deletar')
def deletar_genero(id):
    genero = Genero.query.get_or_404(id)
    db.session.delete(genero)
    db.session.commit()
    flash('Gênero deletado!')
    return redirect(url_for('main.listar_generos'))

# Rotas para Jogos
@bp.route('/jogos')
def listar_jogos():
    jogos = Jogo.query.all()
    return render_template('jogos.html', jogos=jogos)

@bp.route('/jogos/novo', methods=['GET', 'POST'])
def novo_jogo():
    generos = Genero.query.all()
    if request.method == 'POST':
        titulo = request.form['titulo']
        ano_lancamento = request.form.get('ano_lancamento')
        genero_id = request.form.get('genero_id')
        jogo = Jogo(titulo=titulo, ano_lancamento=ano_lancamento, genero_id=genero_id)
        db.session.add(jogo)
        db.session.commit()
        flash('Jogo criado com sucesso!')
        return redirect(url_for('main.listar_jogos'))
    return render_template('novo_jogo.html', generos=generos)

@bp.route('/jogos/<int:id>/editar', methods=['GET', 'POST'])
def editar_jogo(id):
    jogo = Jogo.query.get_or_404(id)
    generos = Genero.query.all()
    if request.method == 'POST':
        jogo.titulo = request.form['titulo']
        jogo.ano_lancamento = request.form.get('ano_lancamento')
        jogo.genero_id = request.form.get('genero_id')
        db.session.commit()
        flash('Jogo atualizado!')
        return redirect(url_for('main.listar_jogos'))
    return render_template('editar_jogo.html', jogo=jogo, generos=generos)

@bp.route('/jogos/<int:id>/deletar')
def deletar_jogo(id):
    jogo = Jogo.query.get_or_404(id)
    db.session.delete(jogo)
    db.session.commit()
    flash('Jogo deletado!')
    return redirect(url_for('main.listar_jogos'))

# Rotas para Listas
@bp.route('/listas')
def listar_listas():
    listas = Lista.query.all()
    return render_template('listas.html', listas=listas)

@bp.route('/listas/nova', methods=['GET', 'POST'])
def nova_lista():
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form.get('descricao')
        lista = Lista(nome=nome, descricao=descricao)
        db.session.add(lista)
        db.session.commit()
        flash('Lista criada com sucesso!')
        return redirect(url_for('main.listar_listas'))
    return render_template('nova_lista.html')

@bp.route('/listas/<int:id>/editar', methods=['GET', 'POST'])
def editar_lista(id):
    lista = Lista.query.get_or_404(id)
    if request.method == 'POST':
        lista.nome = request.form['nome']
        lista.descricao = request.form.get('descricao')
        db.session.commit()
        flash('Lista atualizada!')
        return redirect(url_for('main.listar_listas'))
    return render_template('editar_lista.html', lista=lista)

@bp.route('/listas/<int:id>/deletar')
def deletar_lista(id):
    lista = Lista.query.get_or_404(id)
    db.session.delete(lista)
    db.session.commit()
    flash('Lista deletada!')
    return redirect(url_for('main.listar_listas'))