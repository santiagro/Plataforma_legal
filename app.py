# Importamos la herramienta Flask para habilitar funciones de servidor web 
from flask import Flask, render_template

# Creamos la aplicación principal (instancia del motor web)
# '_name_' Indica que el servidor se ejecutará desde este archivo
app = Flask(__name__)
# Definimos la ruta raíz o página de inicio con el simbolo '/'
@app.route('/')
def inicio ():
    
    # Esta función devuelve el mensaje que el ciudadano verá en su navegador
    return render_template('index.html')
# Bloque de seguridad para iniciar el servidor 
if __name__ == '__main__':
    #Activamos el modo debug para detectar errores y refrescar cambios automáticamente 
    app.run(debug=True)
