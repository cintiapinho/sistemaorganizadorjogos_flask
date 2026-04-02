from app import db

# Tabela de associação para relacionamento muitos-para-muitos entre listas e jogos
lista_jogo = db.Table('lista_jogo',
    db.Column('lista_id', db.Integer, db.ForeignKey('lista.id'), primary_key=True),
    db.Column('jogo_id', db.Integer, db.ForeignKey('jogo.id'), primary_key=True)
)

class Genero(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    jogos = db.relationship('Jogo', backref='genero', lazy=True)

class Jogo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    ano_lancamento = db.Column(db.Integer)
    genero_id = db.Column(db.Integer, db.ForeignKey('genero.id'))

class Lista(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    jogos = db.relationship('Jogo', secondary=lista_jogo, lazy='subquery',
                            backref=db.backref('listas', lazy=True))