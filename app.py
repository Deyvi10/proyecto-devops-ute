from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML  dentro del código para no complicarnos con carpetas extra por ahora
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Calculadora DevOps</title></head>
<body>
    <h2>Calculadora Suma - Proyecto DevOps</h2>
    <form method="post" action="/sumar">
        <input type="number" name="num1" placeholder="Número 1" required>
        <input type="number" name="num2" placeholder="Número 2" required>
        <button type="submit">Sumar</button>
    </form>
    {% if resultado is not none %}
        <h3>Resultado: {{ resultado }}</h3>
    {% endif %}
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, resultado=None)

@app.route('/sumar', methods=['POST'])
def sumar():
    try:
        n1 = int(request.form['num1'])
        n2 = int(request.form['num2'])
        return render_template_string(HTML_TEMPLATE, resultado=n1 + n2)
    except ValueError:
        return render_template_string(HTML_TEMPLATE, resultado="Error")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)