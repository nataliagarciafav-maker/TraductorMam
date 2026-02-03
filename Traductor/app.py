import flask

from audio import generar_audio
from diccionario import diccionario
from traductor import traducir_automatico

app = flask.Flask(__name__)

@app.route('/')
def index():
    return flask.render_template('index.html')

@app.route('/api/traducir', methods=['POST'])
def api_traducir():
    try:
        datos = flask.request.json
        texto = datos.get('texto', '').strip()
        idioma_origen = datos.get('idioma_origen', 'auto')
        
        if not texto:
            return flask.jsonify({'error': 'Por favor, escribe algo para traducir'}), 400
        
        resultado = traducir_automatico(texto, idioma_origen)
        
        if isinstance(resultado, tuple) and len(resultado) == 3:
            es, mam, en = resultado
            return flask.jsonify({
                'es': es,
                'mam': mam,
                'en': en,
                'exitoso': True
            })
        else:
            return flask.jsonify({'error': 'Error en la traducción'}), 400
    except Exception as e:
        return flask.jsonify({'error': str(e)}), 500

@app.route('/api/audio', methods=['POST'])
def api_audio():
    try:
        datos = flask.request.json
        texto = datos.get('texto', '').strip()
        idioma = datos.get('idioma', 'es').strip()
        
        if not texto:
            return flask.jsonify({'error': 'Por favor, proporciona texto para generar audio'}), 400
        
        # Mensaje informativo para MAM
        if idioma == 'mam':
            return flask.jsonify({
                'advertencia': '⚠️ El idioma Mam aún no tiene soporte de audio directo. Se está reproduciendo la versión en español de la frase.',
                'idioma_alternativo': 'es'
            }), 201
        
        ruta = generar_audio(texto, idioma, f"audio_{idioma}")
        
        return flask.send_file(
            ruta,
            mimetype='audio/mpeg',
            as_attachment=True,
            download_name=f'audio_{idioma}.mp3'
        )
    except ImportError:
        return flask.jsonify({'error': 'Necesita instalar: pip install gtts'}), 500
    except Exception as e:
        return flask.jsonify({'error': f'Error al generar audio: {str(e)}'}), 500

@app.route('/api/creditos', methods=['GET'])
def api_creditos():
    return flask.jsonify({
        'titulo': '🌿 TRADUCTOR MAM 🌿',
        'desarrollado': 'Desarrollado por: Natalia Isabel Garcia Faviel',
        'proposito': 'Preservando la lengua Mam',
        'idiomas': 'Español, Mam, Inglés',
        'mensaje': '📖 CÓMO FUNCIONA EL TRADUCTOR\n\n1️⃣ Escribe una frase en español, Mam o inglés\n2️⃣ Presiona el botón "Traducir Ahora"\n3️⃣ Obtén las traducciones automáticas en los tres idiomas\n4️⃣ Reproduce el audio en Español e Inglés\n\n💬 CARACTERÍSTICAS ADICIONALES\n✓ Diccionario con 238 frases trilingües\n✓ Soporte para traducción automática\n✓ Reproducción de audio en múltiples idiomas\n✓ Interfaz intuitiva y moderna\n\n👤 Desarrollado por: Natalia Isabel Garcia Faviel\n🌍 Misión: Preservar y promover la lengua Mam'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
