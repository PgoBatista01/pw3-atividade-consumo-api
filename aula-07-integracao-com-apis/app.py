# ==========================================
# BIBLIOTECA DA FLOR DOURADA
# ==========================================

# Importando o Flask
from flask import Flask

# Importando PyMySQL
import pymysql

# Importando o banco de dados
from models.database import db

# Importando as rotas
from controllers import routes

# ==========================================
# CONFIGURAÇÕES
# ==========================================

# Nome do banco de dados
DB_NAME = 'biblioteca_virtual'

# ==========================================
# CRIANDO A APLICAÇÃO FLASK
# ==========================================

app = Flask(
    __name__,
    template_folder='views'
)

# ==========================================
# CONFIGURAÇÕES DA APLICAÇÃO
# ==========================================

# Nome do banco
app.config['DATABASE_NAME'] = DB_NAME

# Configuração do SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f'mysql+pymysql://root:@localhost/{DB_NAME}'
)

# Desativando o rastreamento desnecessário
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Chave secreta para sessões e mensagens flash
app.config['SECRET_KEY'] = 'biblioteca_virtual'

# ==========================================
# INICIALIZANDO SQLALCHEMY
# ==========================================

db.init_app(app)

# ==========================================
# INICIALIZANDO AS ROTAS
# ==========================================

routes.init_app(app)

# ==========================================
# INICIANDO A APLICAÇÃO
# ==========================================

if __name__ == '__main__':

    connection = None

    # ==========================================
    # CONECTANDO AO MYSQL
    # ==========================================

    try:

        connection = pymysql.connect(

            host='localhost',

            user='root',

            password='',

            charset='utf8mb4',

            cursorclass=pymysql.cursors.DictCursor

        )

        # ==========================================
        # CRIANDO O BANCO DE DADOS
        # ==========================================

        with connection.cursor() as cursor:

            cursor.execute(

                f'''
                CREATE DATABASE IF NOT EXISTS {DB_NAME}
                CHARACTER SET utf8mb4
                COLLATE utf8mb4_unicode_ci
                '''

            )

        connection.commit()

        print(
            f'O banco de dados "{DB_NAME}" '
            'foi criado/verificado com sucesso!'
        )

    except Exception as error:

        print(
            f'Ocorreu um erro ao criar o banco de dados: {error}'
        )

    finally:

        if connection:

            connection.close()

    # ==========================================
    # CRIANDO AS TABELAS
    # ==========================================

    with app.app_context():

        db.create_all()

        print(
            'Tabelas da Biblioteca da Flor Dourada '
            'criadas com sucesso!'
        )

    # ==========================================
    # INICIANDO O SERVIDOR
    # ==========================================

    print(
        'Biblioteca da Flor Dourada iniciada!'
    )

    print(
        'Acesse: http://localhost:5000'
    )

    app.run(

        host='127.0.0.1',

        port=5000,

        debug=True

    )