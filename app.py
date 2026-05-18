from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# --- CONFIGURACIÓN DEL ÁRBOL DE DECISIONES (NÚCLEO NEURAL) ---
# Este diccionario define la "inteligencia" del bot por niveles.
TREE_DATA = {
    'inicio': {
        'text': 'Bienvenido al núcleo central de MGG Multiverse. Identidad nivel OMEGA confirmada. ¿Qué sector desea auditar?',
        'options': [
            {'id': 'hardware', 'label': 'Infraestructura Hardware'},
            {'id': 'ia_sistemas', 'label': 'Protocolos de IA'},
            {'id': 'proyectos', 'label': 'Proyectos Especiales'}
        ]
    },
    
    # --- NIVEL 1: HARDWARE ---
    'hardware': {
        'text': 'Sector Hardware: Actualmente operando bajo arquitectura Apple Silicon y sensores Logitech Predator. Seleccione un componente:',
        'options': [
            {'id': 'apple_m3', 'label': 'Apple M3 Neural Hub'},
            {'id': 'logitech_optics', 'label': 'Óptica Predator 16K'},
            {'id': 'inicio', 'label': '<< Volver al Inicio'}
        ]
    },
    'apple_m3': {
        'text': 'El chip Apple M3 gestiona 16 núcleos neuronales. Latencia actual: 0.4ms. Rendimiento: 100% nominal.',
        'options': [
            {'id': 'temperatura', 'label': 'Verificar Temperatura'},
            {'id': 'hardware', 'label': '<< Volver a Hardware'},
            {'id': 'inicio', 'label': 'Finalizar'}
        ]
    },
    'temperatura': {
        'text': 'Sensores térmicos indican 32°C en el núcleo. Refrigeración pasiva por grafeno funcionando.',
        'options': [{'id': 'inicio', 'label': '<< Menú Principal'}]
    },
    'logitech_optics': {
        'text': 'Sensores Logitech Predator 16K calibrados. Rango dinámico LiDAR extendido a 360 grados.',
        'options': [
            {'id': 'night_vision', 'label': 'Estado Visión Nocturna'},
            {'id': 'hardware', 'label': '<< Volver a Hardware'}
        ]
    },

    # --- NIVEL 1: IA ---
    'ia_sistemas': {
        'text': 'Neural-OS v10.1 activo. Todas las directivas éticas de MGG están bloqueadas y seguras.',
        'options': [
            {'id': 'latencia', 'label': 'Reporte de Latencia'},
            {'id': 'kernel', 'label': 'Estado del Kernel'},
            {'id': 'inicio', 'label': '<< Volver'}
        ]
    },
    'latencia': {
        'text': 'Sincronización global vía Starlink 6G establecida. Latencia media: 12ms entre Londres y Cupertino.',
        'options': [{'id': 'inicio', 'label': 'Entendido'}]
    },

    # --- NIVEL 1: PROYECTOS ---
    'proyectos': {
        'text': 'Accediendo a archivos clasificados. Mostrando unidades activas en el Multiverso:',
        'options': [
            {'id': 'sentinel_status', 'label': 'Sentinel H-7 Alpha'},
            {'id': 'mini_status', 'label': 'Flota Mini-Robot'},
            {'id': 'inicio', 'label': '<< Volver'}
        ]
    },
    'sentinel_status': {
        'text': 'Unidad Sentinel H-7 Alpha ubicada en Sector 7. Tarea: Patrullaje de seguridad biónica.',
        'options': [{'id': 'inicio', 'label': 'Cerrar Archivo'}]
    }
}

# --- RUTAS DE NAVEGACIÓN ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/humanoide')
def humanoide():
    return render_template('humanoide.html')

@app.route('/mini_robot')
def mini_robot():
    return render_template('mini_robot.html')

@app.route('/animal')
def animal():
    return render_template('animal.html')

@app.route('/conocenos')
def conocenos():
    return render_template('conocenos.html')

@app.route('/ecologico')
def ecologico():
    return render_template('ecologico.html')

@app.route('/404')
def error_404():
    return render_template('404.html')

# --- ENDPOINT DEL CHATBOT ---

@app.route('/get_response', methods=['POST'])
def get_response():
    try:
        data = request.get_json()
        
        # 1. Si el usuario pulsó un botón (recibimos un ID)
        if 'id' in data:
            question_id = data['id']
            # Buscamos en el árbol, si no existe devolvemos el inicio
            response_data = TREE_DATA.get(question_id, TREE_DATA['inicio'])
            return jsonify(response_data)
        
        # 2. Si el usuario escribió un mensaje manual
        else:
            user_msg = data.get('message', '').lower()
            
            # Respuesta genérica elegante si escribe manualmente
            respuestas_fallback = [
                "Comando manual recibido. El núcleo MGG sugiere seguir los protocolos del árbol de decisiones.",
                "Solicitud de datos sobre '{}' en cola de procesamiento. Por favor, use la interfaz táctil.",
                "Acceso nivel OMEGA requerido para comandos libres. Use las opciones predefinidas."
            ]
            
            return jsonify({
                'text': random.choice(respuestas_fallback).format(user_msg),
                'options': [{'id': 'inicio', 'label': 'Resetear Interfaz'}]
            })

    except Exception as e:
        print(f"Error en el servidor: {e}")
        return jsonify({'text': 'Error de conexión con el núcleo.', 'options': []}), 500

# --- MANEJADOR DE ERRORES ---
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)