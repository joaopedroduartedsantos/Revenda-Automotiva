# importa o conector do MySQL
import mysql.connector

# importa ferramentas do Flask
from flask import Flask, render_template, request, redirect, url_for, flash

# cria a aplicação Flask
app = Flask(__name__)

# chave necessária para usar flash (mensagens)
app.secret_key = '123456'

# conexão com o banco de dados
conexao = mysql.connector.connect(
    host='localhost',        # endereço do banco
    user='root',             # usuário
    password='Carvoeiro17.', # senha
    database='revenda'       # banco criado
)

# cursor usado para executar comandos SQL
cursor = conexao.cursor()


# ROTA: página inicial
@app.route('/')
def home():
    return render_template('index.html')


# ROTA: cadastrar carro
@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():

    # se o formulário foi enviado
    if request.method == 'POST':

        # captura dados do formulário
        marca = request.form['marca']
        modelo = request.form['modelo']
        ano = request.form['ano']
        preco = request.form['preco']

        # comando SQL de inserção
        sql = "INSERT INTO carros (marca, modelo, ano, preco) VALUES (%s, %s, %s, %s)"
        valores = (marca, modelo, ano, preco)

        # executa e salva no banco
        cursor.execute(sql, valores)
        conexao.commit()

        # mensagem de sucesso
        flash("Carro cadastrado com sucesso!")

        # redireciona para listagem
        return redirect(url_for('listar'))

    # se for GET, apenas abre a página
    return render_template('cadastrar.html')


# ROTA: listar carros
@app.route('/listar')
def listar():

    busca = request.args.get('busca')  # pega o que foi digitado

    if busca:
        # busca no banco usando LIKE, o qual serve para buscar parecidos, além disso a % serve como se fosse qualquer coisa digitada
        sql = "SELECT * FROM carros WHERE marca LIKE %s OR modelo LIKE %s"
        valor = ('%' + busca + '%', '%' + busca + '%')
        cursor.execute(sql, valor)
    else:
        # se não digitou nada, mostra tudo
        cursor.execute("SELECT * FROM carros")

    dados = cursor.fetchall()

    carros = []
    for d in dados:
        carro = {
            'id': d[0],
            'marca': d[1],
            'modelo': d[2],
            'ano': d[3],
            'preco': d[4]
        }
        carros.append(carro)

    return render_template('listar.html', carros=carros)


# ROTA: excluir carro
@app.route('/excluir/<int:id>')
def excluir(id):

    # comando SQL para deletar
    sql = "DELETE FROM carros WHERE id = %s"
    cursor.execute(sql, (id,))
    conexao.commit()

    # mensagem de sucesso
    flash("Carro excluído com sucesso!")

    # volta para listagem
    return redirect(url_for('listar'))


# ROTA: editar carro
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    # se enviou o formulário
    if request.method == 'POST':

        marca = request.form['marca']
        modelo = request.form['modelo']
        ano = request.form['ano']
        preco = request.form['preco']

        # comando SQL de atualização
        sql = "UPDATE carros SET marca=%s, modelo=%s, ano=%s, preco=%s WHERE id=%s"
        valores = (marca, modelo, ano, preco, id)

        cursor.execute(sql, valores)
        conexao.commit()

        # mensagem de sucesso
        flash("Carro atualizado com sucesso!")

        # redireciona para listagem
        return redirect(url_for('listar'))

    # se for GET, busca o carro
    cursor.execute("SELECT * FROM carros WHERE id = %s", (id,))
    dado = cursor.fetchone()

    carro = {
        'id': dado[0],
        'marca': dado[1],
        'modelo': dado[2],
        'ano': dado[3],
        'preco': dado[4]
    }

    return render_template('editar.html', carro=carro)


# inicia o servidor
if __name__ == '__main__':
    app.run(debug=True)