from flask import render_template, request, redirect, url_for, flash, session
from markupsafe import Markup

from models.database import Livro, Categoria, Usuario, db

from werkzeug.security import generate_password_hash, check_password_hash

import urllib.request
import json


def init_app(app):

    # ==========================================
    # LISTAS TEMPORÁRIAS
    # ==========================================

    listaCategorias = [
        'Romance',
        'Ficção Científica',
        'Fantasia',
        'Aventura',
        'Terror'
    ]

    listaLivros = [
        {
            'titulo': 'Dom Casmurro',
            'autor': 'Machado de Assis',
            'ano': 1899,
            'categoria': 'Romance'
        }
    ]


    # ==========================================
    # PÁGINA INICIAL
    # ==========================================

    @app.route('/')
    def home():
        return render_template('index.html')


    # ==========================================
    # LIVROS
    # ==========================================

    @app.route('/livros')
    def livros():

        titulo = "Dom Casmurro"
        autor = "Machado de Assis"
        ano = 1899

        autores = [
            'Machado de Assis',
            'J.K. Rowling',
            'George Orwell',
            'Clarice Lispector',
            'Monteiro Lobato'
        ]

        return render_template(
            'livros.html',
            titulo=titulo,
            autor=autor,
            ano=ano,
            autores=autores
        )


    # ==========================================
    # CATEGORIAS
    # ==========================================

    @app.route('/categorias', methods=['GET', 'POST'])
    def categorias():

        if request.method == 'POST':

            nova_categoria = request.form.get('novaCategoria')

            if nova_categoria:
                listaCategorias.append(nova_categoria)

        return render_template(
            'categorias.html',
            listaCategorias=listaCategorias
        )


    # ==========================================
    # CADASTRAR LIVROS
    # ==========================================

    @app.route('/cadlivros', methods=['GET', 'POST'])
    def cadlivros():

        if request.method == 'POST':

            novo_livro = {
                'titulo': request.form.get('titulo'),
                'autor': request.form.get('autor'),
                'ano': request.form.get('ano'),
                'categoria': request.form.get('categoria')
            }

            listaLivros.append(novo_livro)

            return redirect(url_for('cadlivros'))

        return render_template(
            'cadlivros.html',
            listaLivros=listaLivros
        )


    # ==========================================
    # BIBLIOTECA - CRUD
    # ==========================================

    @app.route('/biblioteca', methods=['GET', 'POST'])
    @app.route('/biblioteca/delete/<int:id>')
    def biblioteca(id=None):

        # EXCLUIR
        if id is not None:

            livro = Livro.query.get(id)

            if livro:

                db.session.delete(livro)
                db.session.commit()

            return redirect(url_for('biblioteca'))


        # CADASTRAR
        if request.method == 'POST':

            titulo = request.form.get('titulo')
            autor = request.form.get('autor')
            ano = request.form.get('ano')
            categoria = request.form.get('categoria')

            novo_livro = Livro(
                titulo,
                autor,
                ano,
                categoria
            )

            db.session.add(novo_livro)
            db.session.commit()

            return redirect(url_for('biblioteca'))


        # LISTAR
        livros_banco = Livro.query.all()

        return render_template(
            'biblioteca.html',
            livros=livros_banco
        )


    # ==========================================
    # EDITAR LIVRO
    # ==========================================

    @app.route('/biblioteca/editar/<int:id>', methods=['GET', 'POST'])
    def editar_livro(id):

        livro = Livro.query.get(id)

        if not livro:
            flash(
                'Livro não encontrado.',
                'danger'
            )

            return redirect(url_for('biblioteca'))


        if request.method == 'POST':

            livro.titulo = request.form.get('titulo')
            livro.autor = request.form.get('autor')
            livro.ano = request.form.get('ano')
            livro.categoria = request.form.get('categoria')

            db.session.commit()

            flash(
                'Livro alterado com sucesso!',
                'success'
            )

            return redirect(url_for('biblioteca'))


        return render_template(
            'editLivro.html',
            livro=livro
        )


    # ==========================================
    # CATEGORIAS DO BANCO
    # ==========================================

    @app.route('/biblioteca_categoria', methods=['GET', 'POST'])
    def biblioteca_categoria():

        if request.method == 'POST':

            nome = request.form.get('nome')

            if nome:

                categoria_existente = Categoria.query.filter_by(
                    nome=nome
                ).first()

                if categoria_existente:

                    flash(
                        'Essa categoria já existe.',
                        'danger'
                    )

                else:

                    nova_categoria = Categoria(nome)

                    db.session.add(nova_categoria)
                    db.session.commit()

                    flash(
                        'Categoria cadastrada com sucesso!',
                        'success'
                    )

            return redirect(
                url_for('biblioteca_categoria')
            )


        categorias_banco = Categoria.query.all()

        return render_template(
            'biblioteca_categoria.html',
            categorias=categorias_banco
        )


    # ==========================================
    # CADASTRO DE USUÁRIO
    # ==========================================

    @app.route('/cadastro', methods=['GET', 'POST'])
    def cadastro():

        if request.method == 'POST':

            email = request.form.get('email')
            senha = request.form.get('senha')


            # Verificando se já existe
            usuario = Usuario.query.filter_by(
                email=email
            ).first()


            if usuario:

                msg_usuario = Markup(
                    "Usuário já cadastrado. "
                    "Faça o <a href='/login'>login</a>."
                )

                flash(
                    msg_usuario,
                    'danger'
                )

                return redirect(
                    url_for('cadastro')
                )


            # Criptografando senha
            senha_com_hash = generate_password_hash(
                senha,
                method='scrypt'
            )


            novo_usuario = Usuario(
                email=email,
                senha=senha_com_hash
            )


            db.session.add(novo_usuario)
            db.session.commit()


            msg_cadastro = Markup(
                "Cadastro realizado com sucesso! "
                "Você já pode fazer o "
                "<a href='/login'>login</a>."
            )

            flash(
                msg_cadastro,
                'success'
            )

            return redirect(
                url_for('cadastro')
            )


        return render_template(
            'cadastro.html'
        )


    # ==========================================
    # LOGIN
    # ==========================================

    @app.route('/login', methods=['GET', 'POST'])
    def login():

        if request.method == 'POST':

            email = request.form.get('email')
            senha = request.form.get('senha')


            usuario = Usuario.query.filter_by(
                email=email
            ).first()


            if usuario:

                if check_password_hash(
                    usuario.senha,
                    senha
                ):

                    session['usuario_id'] = usuario.id
                    session['usuario_email'] = usuario.email

                    flash(
                        'Login realizado com sucesso! '
                        'Bem-vindo à Biblioteca da Flor Dourada!',
                        'success'
                    )

                    return redirect(
                        url_for('home')
                    )


            flash(
                'E-mail ou senha incorretos.',
                'danger'
            )


        return render_template(
            'login.html'
        )


    # ==========================================
    # API GUTENDEX - LISTA DE LIVROS
    # ==========================================

    @app.route('/apilivros')
    def apilivros():

        try:

            # Endereço da API
            url = 'https://gutendex.com/books/'


            # Criando requisição
            requisicao = urllib.request.Request(
                url,
                headers={
                    'User-Agent': 'Mozilla/5.0'
                }
            )


            # Fazendo a requisição
            resposta = urllib.request.urlopen(
                requisicao,
                timeout=10
            )


            # Lendo os dados
            dados = resposta.read()


            # Transformando JSON em Python
            resultado = json.loads(dados)


            # Pegando somente os livros
            listaLivrosAPI = resultado.get(
                'results',
                []
            )


            return render_template(
                'apilivros.html',
                listaLivros=listaLivrosAPI
            )


        except Exception as erro:

            print(
                'ERRO NA API GUTENDEX:',
                erro
            )

            return render_template(
                'apilivros.html',
                listaLivros=[],
                erro_api=str(erro)
            )


    # ==========================================
    # API GUTENDEX - DETALHES DO LIVRO
    # ==========================================

    @app.route('/apilivros/<int:id>')
    def livro_info(id):

        try:

            # URL do livro específico
            url = f'https://gutendex.com/books/{id}'


            # Criando requisição
            requisicao = urllib.request.Request(
                url,
                headers={
                    'User-Agent': 'Mozilla/5.0'
                }
            )


            # Fazendo requisição
            resposta = urllib.request.urlopen(
                requisicao,
                timeout=10
            )


            # Lendo dados
            dados = resposta.read()


            # Convertendo JSON
            livroInfo = json.loads(dados)


            return render_template(
                'livroInfo.html',
                livroInfo=livroInfo
            )


        except Exception as erro:

            print(
                'ERRO AO BUSCAR LIVRO:',
                erro
            )

            return f'''
                <div style="font-family: Arial; padding: 30px;">
                    <h2>Livro não encontrado</h2>
                    <p>Erro: {erro}</p>
                    <a href="/apilivros">
                        Voltar para os livros
                    </a>
                </div>
            '''