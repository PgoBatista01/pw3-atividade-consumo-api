# Importando o Flask-SQLAlchemy
from flask_sqlalchemy import SQLAlchemy

# Carregando o SQLAlchemy em uma variável
db = SQLAlchemy()


# ==========================================
# TABELA DE LIVROS
# ==========================================

class Livro(db.Model):

    # Nome da tabela no banco
    __tablename__ = 'livros'

    # Definindo os atributos
    id = db.Column(db.Integer, primary_key=True)

    titulo = db.Column(db.String(150), nullable=False)

    autor = db.Column(db.String(150), nullable=False)

    ano = db.Column(db.Integer)

    categoria = db.Column(db.String(150))

    # Método construtor
    def __init__(self, titulo, autor, ano, categoria):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.categoria = categoria


# ==========================================
# TABELA DE CATEGORIAS
# ==========================================

class Categoria(db.Model):

    # Nome da tabela
    __tablename__ = 'categorias'

    # Definindo os atributos
    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    # Método construtor
    def __init__(self, nome):
        self.nome = nome


# ==========================================
# TABELA DE USUÁRIOS
# ==========================================

class Usuario(db.Model):

    __tablename__ = 'usuarios'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    email = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )

    senha = db.Column(
        db.String(255),
        nullable=False
    )

    def __init__(self, email, senha):
        self.email = email
        self.senha = senha