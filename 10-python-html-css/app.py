# INSTALAR UM PROGRAMA.
# pip install flask
from flask import Flask, render_template

app = Flask(__name__)

# FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL (index.html)
@app.route('/')
def home():
    return render_template('index.html')

# ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/sobre.
@app.route('/sobre')
def sobre():
    # CARREGA A PÁGINA sobre.html
    return render_template('sobre.html')

@app.route('/servico')
def servico():
    # CARREGA A PÁGINA sobre.html
    return render_template('servico.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (app.py).
if __name__ == '__main__':
    app.run(debug=True)