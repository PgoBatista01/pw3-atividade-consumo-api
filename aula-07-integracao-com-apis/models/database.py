# ==========================================
# IMPORTANDO O FLASK-SQLALCHEMY
# ==========================================

from flask_sqlalchemy import SQLAlchemy

# ==========================================
# INSTÂNCIA DO SQLALCHEMY
# ==========================================

db = SQLAlchemy()

# ==========================================
# TABELA DE LIVROS
# ==========================================

class Livro(db.Model):
    # Nome da tabela no banco
    __tablename__ = 'livros'

    # ==========================================
    # CAMPOS
    # ==========================================

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    titulo = db.Column(
        db.String(150),
        nullable=False
    )

    autor = db.Column(
        db.String(150),
        nullable=False
    )

    ano = db.Column(
        db.Integer
    )

    categoria = db.Column(
        db.String(150)
    )

    # ==========================================
    # CONSTRUTOR
    # ==========================================

    def __init__(
        self,
        titulo,
        autor,
        ano=None,
        categoria=None
    ):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.categoria = categoria

    # ==========================================
    # REPRESENTAÇÃO DO LIVRO
    # ==========================================

    def __repr__(self):
        return f'<Livro {self.titulo}>'

# ==========================================
# TABELA DE CATEGORIAS
# ==========================================

class Categoria(db.Model):
    # Nome da tabela
    __tablename__ = 'categorias'

    # ==========================================
    # CAMPOS
    # ==========================================

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nome = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    # ==========================================
    # CONSTRUTOR
    # ==========================================

    def __init__(
        self,
        nome
    ):
        self.nome = nome

    # ==========================================
    # REPRESENTAÇÃO DA CATEGORIA
    # ==========================================

    def __repr__(self):
        return f'<Categoria {self.nome}>'

# ==========================================
# TABELA DE USUÁRIOS
# ==========================================

class Usuario(db.Model):
    # Nome da tabela
    __tablename__ = 'usuarios'

    # ==========================================
    # CAMPOS
    # ==========================================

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

    # ==========================================
    # CONSTRUTOR
    # ==========================================

    def __init__(
        self,
        email,
        senha
    ):
        self.email = email
        self.senha = senha

    # ==========================================
    # REPRESENTAÇÃO DO USUÁRIO
    # ==========================================

    def __repr__(self):
        return f'<Usuario {self.email}>'