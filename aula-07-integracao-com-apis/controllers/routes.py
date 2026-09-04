# ==========================================
# IMPORTAÇÕES
# ==========================================

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from markupsafe import Markup

from models.database import (
    Livro,
    Categoria,
    Usuario,
    db
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

import urllib.request
import urllib.parse
import urllib.error
import json
# ==========================================
# INICIALIZAR ROTAS
# ==========================================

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
        return render_template(
            'index.html'
        )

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

    @app.route(
        '/categorias',
        methods=['GET', 'POST']
    )
    def categorias():

        if request.method == 'POST':

            nova_categoria = request.form.get(
                'novaCategoria'
            )

            if nova_categoria:

                listaCategorias.append(
                    nova_categoria
                )

                flash(
                    'Categoria adicionada com sucesso!',
                    'success'
                )

            return redirect(
                url_for('categorias')
            )

        return render_template(
            'categorias.html',
            listaCategorias=listaCategorias
        )

    # ==========================================
    # CADASTRAR LIVROS
    # ==========================================

    @app.route(
        '/cadlivros',
        methods=['GET', 'POST']
    )
    def cadlivros():

        if request.method == 'POST':

            novo_livro = {

                'titulo': request.form.get(
                    'titulo'
                ),

                'autor': request.form.get(
                    'autor'
                ),

                'ano': request.form.get(
                    'ano'
                ),

                'categoria': request.form.get(
                    'categoria'
                )
            }

            listaLivros.append(
                novo_livro
            )

            flash(
                'Livro cadastrado com sucesso!',
                'success'
            )

            return redirect(
                url_for('cadlivros')
            )

        return render_template(
            'cadlivros.html',
            listaLivros=listaLivros
        )

    # ==========================================
    # BIBLIOTECA - CRUD
    # ==========================================

    @app.route(
        '/biblioteca',
        methods=['GET', 'POST']
    )
    @app.route(
        '/biblioteca/delete/<int:id>'
    )
    def biblioteca(id=None):

        # ==========================================
        # EXCLUIR
        # ==========================================

        if id is not None:

            livro = db.session.get(
                Livro,
                id
            )

            if livro:

                db.session.delete(
                    livro
                )

                db.session.commit()

                flash(
                    'Livro excluído com sucesso!',
                    'success'
                )

            else:

                flash(
                    'Livro não encontrado.',
                    'danger'
                )

            return redirect(
                url_for('biblioteca')
            )

        # ==========================================
        # CADASTRAR
        # ==========================================

        if request.method == 'POST':

            titulo = request.form.get(
                'titulo'
            )

            autor = request.form.get(
                'autor'
            )

            ano = request.form.get(
                'ano'
            )

            categoria = request.form.get(
                'categoria'
            )

            # Verificando campos obrigatórios

            if not titulo or not autor:

                flash(
                    'Preencha o título e o autor.',
                    'danger'
                )

                return redirect(
                    url_for('biblioteca')
                )

            novo_livro = Livro(

                titulo=titulo,

                autor=autor,

                ano=ano,

                categoria=categoria
            )

            db.session.add(
                novo_livro
            )

            db.session.commit()

            flash(
                'Livro cadastrado com sucesso!',
                'success'
            )

            return redirect(
                url_for('biblioteca')
            )

        # ==========================================
        # LISTAR
        # ==========================================

        livros_banco = Livro.query.all()

        return render_template(
            'biblioteca.html',
            livros=livros_banco
        )

    # ==========================================
    # EDITAR LIVRO
    # ==========================================

    @app.route(
        '/biblioteca/editar/<int:id>',
        methods=['GET', 'POST']
    )
    def editar_livro(id):

        livro = db.session.get(
            Livro,
            id
        )

        if not livro:

            flash(
                'Livro não encontrado.',
                'danger'
            )

            return redirect(
                url_for('biblioteca')
            )

        # ==========================================
        # SALVAR ALTERAÇÕES
        # ==========================================

        if request.method == 'POST':

            livro.titulo = request.form.get(
                'titulo'
            )

            livro.autor = request.form.get(
                'autor'
            )

            livro.ano = request.form.get(
                'ano'
            )

            livro.categoria = request.form.get(
                'categoria'
            )

            db.session.commit()

            flash(
                'Livro alterado com sucesso!',
                'success'
            )

            return redirect(
                url_for('biblioteca')
            )

        # ==========================================
        # EXIBIR PÁGINA DE EDIÇÃO
        # ==========================================

        return render_template(
            'editLivro.html',
            livro=livro
        )

    # ==========================================
    # CATEGORIAS DO BANCO
    # ==========================================

    @app.route(
        '/biblioteca_categoria',
        methods=['GET', 'POST']
    )
    def biblioteca_categoria():

        if request.method == 'POST':

            nome = request.form.get(
                'nome'
            )

            if nome:

                nome = nome.strip()

                categoria_existente = Categoria.query.filter_by(
                    nome=nome
                ).first()

                if categoria_existente:

                    flash(
                        'Essa categoria já existe.',
                        'danger'
                    )

                else:

                    nova_categoria = Categoria(
                        nome=nome
                    )

                    db.session.add(
                        nova_categoria
                    )

                    db.session.commit()

                    flash(
                        'Categoria cadastrada com sucesso!',
                        'success'
                    )

            return redirect(
                url_for(
                    'biblioteca_categoria'
                )
            )

        categorias_banco = Categoria.query.all()

        return render_template(
            'biblioteca_categoria.html',
            categorias=categorias_banco
        )

    # ==========================================
    # CADASTRO DE USUÁRIO
    # ==========================================

    @app.route(
        '/cadastro',
        methods=['GET', 'POST']
    )
    def cadastro():

        if request.method == 'POST':

            email = request.form.get(
                'email'
            )

            senha = request.form.get(
                'senha'
            )

            # Verificando campos

            if not email or not senha:

                flash(
                    'Preencha todos os campos.',
                    'danger'
                )

                return redirect(
                    url_for('cadastro')
                )

            # ==========================================
            # VERIFICANDO SE O USUÁRIO EXISTE
            # ==========================================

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

            # ==========================================
            # CRIPTOGRAFANDO SENHA
            # ==========================================

            senha_com_hash = generate_password_hash(
                senha,
                method='scrypt'
            )

            # ==========================================
            # CRIANDO USUÁRIO
            # ==========================================

            novo_usuario = Usuario(

                email=email,

                senha=senha_com_hash
            )

            db.session.add(
                novo_usuario
            )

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

    @app.route(
        '/login',
        methods=['GET', 'POST']
    )
    def login():

        if request.method == 'POST':

            email = request.form.get(
                'email'
            )

            senha = request.form.get(
                'senha'
            )

            # ==========================================
            # BUSCANDO USUÁRIO
            # ==========================================

            usuario = Usuario.query.filter_by(
                email=email
            ).first()

            if usuario:

                senha_correta = check_password_hash(
                    usuario.senha,
                    senha
                )

                if senha_correta:

                    # Salvando sessão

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
    # LOGOUT
    # ==========================================

    @app.route('/logout')
    def logout():

        session.clear()

        flash(
            'Você saiu da sua conta.',
            'success'
        )

        return redirect(
            url_for('home')
        )

    # ==========================================
    # API GUTENDEX
    # LISTA DE LIVROS
    # ==========================================

    @app.route('/apilivros')
    def apilivros():

        try:

            # URL CORRETA DA API

            url = (
                'https://gutendex.com/books/'
            )

            # ==========================================
            # CRIANDO REQUISIÇÃO
            # ==========================================

            requisicao = urllib.request.Request(

                url,

                headers={
                    'User-Agent': 'Mozilla/5.0'
                }
            )

            # ==========================================
            # FAZENDO A REQUISIÇÃO
            # ==========================================

            with urllib.request.urlopen(
                requisicao,
                timeout=20
            ) as resposta:

                dados = resposta.read()

            # ==========================================
            # CONVERTENDO JSON
            # ==========================================

            resultado = json.loads(
                dados.decode('utf-8')
            )

            # ==========================================
            # PEGANDO LIVROS
            # ==========================================

            listaLivrosAPI = resultado.get(
                'results',
                []
            )

            return render_template(
                'apilivros.html',
                listaLivros=listaLivrosAPI,
                erro_api=None
            )

        # ==========================================
        # TIMEOUT
        # ==========================================

        except TimeoutError:

            erro_api = (
                'A API demorou muito para responder. '
                'Tente novamente.'
            )

            return render_template(
                'apilivros.html',
                listaLivros=[],
                erro_api=erro_api
            )

        # ==========================================
        # ERRO HTTP
        # ==========================================

        except urllib.error.HTTPError as erro:

            print(
                'ERRO HTTP NA API:',
                erro
            )

            return render_template(
                'apilivros.html',
                listaLivros=[],
                erro_api=f'Erro HTTP: {erro.code}'
            )

        # ==========================================
        # OUTROS ERROS
        # ==========================================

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
    # API GUTENDEX
    # DETALHES DO LIVRO
    # ==========================================

    @app.route('/apilivros/<int:id>')
    def livro_info(id):

        try:

            # ==========================================
            # URL CORRETA DO LIVRO
            # ==========================================

            url = (
                f'https://gutendex.com/books/{id}'
            )

            # ==========================================
            # CRIANDO REQUISIÇÃO
            # ==========================================

            requisicao = urllib.request.Request(

                url,

                headers={
                    'User-Agent': 'Mozilla/5.0'
                }
            )

            # ==========================================
            # FAZENDO REQUISIÇÃO
            # ==========================================

            with urllib.request.urlopen(
                requisicao,
                timeout=20
            ) as resposta:

                dados = resposta.read()

            # ==========================================
            # CONVERTENDO JSON
            # ==========================================

            livroInfo = json.loads(
                dados.decode('utf-8')
            )

            # ==========================================
            # EXIBINDO INFORMAÇÕES
            # ==========================================

            return render_template(
                'livroInfo.html',
                livroInfo=livroInfo
            )

        # ==========================================
        # TIMEOUT
        # ==========================================

        except TimeoutError:

            return render_template(
                'erro.html',
                erro=(
                    'A API demorou muito para responder. '
                    'Tente novamente.'
                )
            )

        # ==========================================
        # LIVRO NÃO ENCONTRADO
        # ==========================================

        except urllib.error.HTTPError as erro:

            if erro.code == 404:

                mensagem = (
                    'Livro não encontrado.'
                )

            else:

                mensagem = (
                    f'Erro ao acessar a API. '
                    f'Código: {erro.code}'
                )

            return render_template(
                'erro.html',
                erro=mensagem
            )

        # ==========================================
        # OUTROS ERROS
        # ==========================================

        except Exception as erro:

            print(
                'ERRO AO BUSCAR LIVRO:',
                erro
            )

            return render_template(
                'erro.html',
                erro=str(erro)
            )

    # ==========================================
    # PESQUISAR LIVROS NA API
    # ==========================================

    @app.route('/pesquisar')
    def pesquisar():

        pesquisa = request.args.get(
            'pesquisa',
            ''
        ).strip()

        # Se não digitou nada

        if not pesquisa:

            return redirect(
                url_for('apilivros')
            )

        try:

            # Codificando o texto pesquisado

            pesquisa_codificada = urllib.parse.quote(
                pesquisa
            )

            # URL de pesquisa

            url = (
                'https://gutendex.com/books/'
                f'?search={pesquisa_codificada}'
            )

            requisicao = urllib.request.Request(

                url,

                headers={
                    'User-Agent': 'Mozilla/5.0'
                }
            )

            with urllib.request.urlopen(
                requisicao,
                timeout=20
            ) as resposta:

                dados = resposta.read()

            resultado = json.loads(
                dados.decode('utf-8')
            )

            listaLivrosAPI = resultado.get(
                'results',
                []
            )

            return render_template(
                'apilivros.html',
                listaLivros=listaLivrosAPI,
                pesquisa=pesquisa,
                erro_api=None
            )

        except Exception as erro:

            print(
                'ERRO NA PESQUISA:',
                erro
            )

            return render_template(
                'apilivros.html',
                listaLivros=[],
                pesquisa=pesquisa,
                erro_api=str(erro)
            )