#==============================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripcion: Punto de entrada de la aplicacion Flask.
#==============================================================

#importa la clase Flask para cerar la aplicacion web y la funcion rende_template para cargar y redenrizar plantillas HTML con Jinja2.
# Permite inicializar la app y mostrar vistas HTML dinamicas dentro de las rutas de proyecto 
from flask import Flask, render_template # Type: ignore

# Crea la instancia principal de la aplicacion flask, usando el nombre del modulo para ubicar recursos y plantillas correctamente.
# Inicializa el servidor web y configura el contexto de la aplicacion para manejar rutas, visitas y archivos estaticos. 
app = Flask(__name__)

#====================================================
# RUTA: INICIO - INDEX
#====================================================

# Define la ruta principal del sitio ("/") y la asocia a una funcion que atendera la solicitud HTTP de inicio
# Indica que cuando un usuario accede a la URL raiz del proyecto, Flask ejecuta la funcion decorada para generar la respuesta correspondientem
@app.route('/') 

# Define la funcion controladora que gestiona la vista de inicio cuando se accede ala ruta principal del sitio.
# Actua como controlador: recibe la peticion del usuario desde la ruta / y retorna la respuesta que se mostrara en el navegador.
def inicio(): 
    
    """Ruta principal del sistema Legalis. 
    Procesa y renderiza la plantilla index.html mediante Jinja2.
    Actua como pagina de inicio (home) del estilo web legalis y es la primera vista del usuario"""
    
    # renderiza la plantilla index.html y la envia como respuesta al navegador para mostrar la pagina de inicio del sitio.
    # carga el archivo HTML desde la carpeta templates, procesa sus bloques dinaicos con jinja2 y devuelve la vista al cliente.
    return render_template('index.html')

#=============================================
# RUTA: PREGUNTAS FRECUENTES
#=============================================

#Elemento: decorado de ruta Flask (@app.route).
#Comentario tecnico: resgistra un puntp de acceso (endpoint) en la aplicacion para la URL especifica '/preguntas'.
#Funcion tecnica: mapea la direccion que el usuario escribe en su navegador hacia una funcion logica en el backend.
#DICCIONARIO: decorador de ruta | es el GPS del servidor | la ruta debe coincidir exactamente con el atributo 'href' de tus enlaces en el HTML
@app.route('/preguntas')

#Elemento: definicion de funcion de python (view fuction)
#Comentario tecnico: declara el bloque de codigo encargado de procesar la solicitud cuando se accede a la ruta definida
#Funcion tecnica: actua como el controlador que orquestara la respuesta que se le entregara al cliente
#DICCIONARIO: funcion de vista | es el motor logico de la pagina | se recomienda que el nombre de la fuuncion sea igual al nombre de la ruta para mayor claridad
def preguntas():
    
    #Elemento: sentencia de retorno con funcion de renderizado de plantillas
    #Comentario tecnico: invoca el motor jinja2 para procesar y enviar el archivo HTML preguntas.html al navegador.
    #Funcion tecnica: conecta la logica del servidor con la interfaz visual (frontend) para mostrar la pagina final al usuario.
    #DICCIONARIO: renderizado | transforma codigo estatico en paginas dinamicas | el archivo mencionado debe existir dentro de la carpeta templates del proyecto.
    return render_template('preguntas.html')

#=============================================
# RUTA: QUIENES SOMOS (IDENTIDAD INSTITUCIONAL)
#=============================================

#Elemento: decorador de ruta en flask
#Comentario tecnico: asocia la URL "/nosotros" con la funcion que se define inmeditamente despues
#Funcion tecnica: Permite que cuando un uuario escriba/ nosotros en el navegador el servidor ejecute la funcion especifica
#DICCIONARIO: @app.route | decorador que registra una direccion web URL en la aplicacion flask | siempre se coloca encima de la funcion que atendera esa ruta
@app.route('/nosotros')

# Elemento: definicion de funcion de python
# Comentario tecnico: declara la funcion llamada "nosotros" que sera ejecutada cuando el usuario visite la ruta asociada
# Funcion tecnica: contiene la logica que generara la respuesta del servidor para la pagina "nosotros"
# Diccionario: funcion | bloque de codigo reutilizable que se ejecuta cuando es llamado | en flask representara una vista (view function)
def nosotros():
    
    # Elemento: funcion render_template de flask
    # Comentario tecnico: Carga el archivo "nosotros.html" desde la carpeta templates y lo envia al navegador del usuario
    # Funcion tecnica: contiene la logica que genera la respuesta del servidor para la pagina "nosotros"
    # Diccionario: funcion | bloque de codigo reutilizable que se ejecute cuando es llamado | en flask representa una vista (view function)
    return render_template('nosotros.html')

# ===========================================================
# RUTA: POLITICA DE PRIVACIDAD (LEGAL)
# ===========================================================

# Elemento: decorador de ruta para la politica de privacidad
# Comentario tecnico: define la URL '/privacidad' que activarar la funcion privacidad cuando un usuario accede a esa direccion 
# Funcion tecnica: permite asociar una ruta especifica del sitio web con una funcion controladora dentro de la aplicacion Flask.
# Diccionario: 
    # @app.route()      | decorador flask | asocia una url con una funcion.
    # '/privacidad' | ruta URL | direccion a la que el usuario accede desde el navegador.
@app.route('/privacidad')

# Elemento: funcion controladora de la vista de politica de privacidad
# Comentario tecnico: define la funcion que se ejecuta cuando el usuario accede ala ruta indicada
# Funcion tecnica: actua como controlador en el patro MVC  (modelo-vista-controlador) gestionando la solicitud determinando que respuesta devolver
# Diccionario: 
    # def | palabra reservada
    # privacidad 1 nombre de funcion | identificador interno de la vista
def privacidad():
    
    # Elemento: renderizacion de plantilla HTML
    # Comentario tecnico: devuelve al navegador el archivo 'privacidad.html' ubicado en la carpeta templates
    # Funcion tecnica: genera la respuesta HTTP mostrando una vista HTML al usuario 
    # Diccionario: 
        # return | instruccion python | devuelve un valor como respuesta de la funcion 
        # render_template() | funcion flask | renderiza un archivo desde la carpeta templates
        # 'privacidad.html' | plantilla HTML | archivo que contiene el contenedor de la pagina
    return render_template('privacidad.html')

#================================================================

# Elemento: condicional de ejecucion principal _(boilerplate)
# Comentario tecnico: evalua la variable especial '__name__' para determinar si el script se esta ejecutando como el programa principal o si esta siendo importado como un modulo
# Funcion tecnica: actua como el tnterruptor de seguridad que autoriza el encendido del servidor Flask
# Diccionario: punto de entrada | protege el codigo de ejecuciones accidentales en otros archivos | es una obligatoria para scripts profesionales en python
if __name__ == '__main__':
    
    #Elemento: metodo de ejecucion de la instancia de la aplicacion flask
    #Comentario tecnico: inicia el servidor web de desarrollo local en la direccion predeterminada (usualmente localhost:5000) con el modo de depuracion activo.
    #Funcion tecnica: pone al sistema en estado de escucha para recibir peticiones y reinica el servidor automaticamente cada vez que guardas un cambio.
    #DICCIONARIO: arrancador de aplicacion | permite probar la web en el tiempo real y ver errores detallados en el navegador | el modo debug=true debe ser desactivado estrictamente antes de desplegr la web a un servidor de produccion.
    app.run(debug=True)
