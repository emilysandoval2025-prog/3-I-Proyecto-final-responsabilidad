import os
from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')

@app.route('/')
def inicio():
    nombre = 'Estudiante'
    return render_template('index.html', nombre=nombre)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
    
@app.route('/acuerdos')
def acuerdos():
    titulo ='Las Reglas Tambien Dependen de Ti'
    descripcion ='Lo que nos corresponde cumplir'
    return render_template('acuerdos.html', titulo=titulo, descripcion=descripcion)

@app.route('/compromiso')
def compromiso():
    titulo ='El compromiso comienza con tus acciones'
    descripcion ='El compromiso escolar consiste en asumir con seriedad nuestras responsabilidades y esforzarnos por cumplir nuestros objetivos académicos.'
    return render_template('compromiso.html', titulo=titulo, descripcion=descripcion)

@app.route('/recursos')
def recursos():
    titulo ='Herramientas para mejorar tu responsabilidad escolar'
    descripcion ='Organizar nuestro tiempo y actividades nos permite cumplir nuestras obligaciones y evitar acumular pendientes.'
    return render_template('recursos.html', titulo=titulo, descripcion=descripcion)

@app.route('/situaciones')
def situaciones():
    titulo ='Las decisiones tienen consecuencias'
    descripcion ='Cada acción que realizamos en la escuela puede generar consecuencias positivas o negativas. Reconocerlas nos ayuda a tomar mejores decisiones.'
    return render_template('situaciones.html', titulo=titulo, descripcion=descripcion)

if __name__ == '__main__':
    app.run(debug=True)

