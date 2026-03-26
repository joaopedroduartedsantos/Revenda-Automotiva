#http://127.0.0.1:5000/

from flask import Flask, render_template, request

app = Flask(__name__)

# lista onde ficam os carros (simulando um banco)
carros = []


# Página inicial
@app.route('/')
def home():
    return render_template('index.html')


# Página de cadastro
@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():

    # se o usuário enviou o formulário
    if request.method == 'POST':
        marca = request.form['marca']
        modelo = request.form['modelo']
        ano = request.form['ano']
        preco = request.form['preco']

        # cria um "objeto" carro (dicionário)
        carro = {
            'marca': marca,
            'modelo': modelo,
            'ano': ano,
            'preco': preco
        }

        # adiciona na lista
        carros.append(carro)

        return "Carro cadastrado com sucesso!"

    # se for só abrir a página
    return render_template('cadastrar.html')


# Página de listagem
@app.route('/listar')
def listar():

    # envia a lista de carros para o HTML
    return render_template('listar.html', carros=carros)


# inicia o servidor
if __name__ == '__main__':
    app.run(debug=True)