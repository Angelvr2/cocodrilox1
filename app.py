from flask import Flask, render_template, request

app = Flask(__name__)



#request -> peticion
#response -> respuesta
#client -> cliente

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/welcome')
def welcome():
    return render_template('index2.html')

@app.route('/hellojs')
def hellojs():
    return render_template('hellojs.html')

@app.route('/calculadora')
def calculadora():
    return render_template('calculadora.html')


@app.route('/realizar_operacion', methods=['POST'])
def realizar_operacion():
    try:
        num1 = float(request.form.get('value1'))
        num2 = float(request.form.get('value2'))
        
        resultado = num1 + num2
        
        return render_template('calculadora.html', resultado = resultado)
    except (ValueError):
        return render_template('calculadora.html', resultado = None)
        
        
        
    
if __name__ == '__main__':
    app.run()