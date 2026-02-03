// Variables globales
let textoActual = {
    es: '',
    mam: '',
    en: ''
};

let idiomaSeleccionado = 'auto';

// Seleccionar idioma
function seleccionarIdioma(idioma) {
    idiomaSeleccionado = idioma;
    
    // Actualizar botones
    const botones = document.querySelectorAll('.btn-idioma');
    botones.forEach(btn => btn.classList.remove('activo'));
    document.querySelector(`[data-idioma="${idioma}"]`).classList.add('activo');
}

// Cambiar de pestaña
function cambiarTab(indice) {
    // Ocultar todas las pestañas
    const tabs = document.querySelectorAll('.tab-contenido');
    tabs.forEach(tab => tab.classList.remove('activo'));
    
    // Mostrar pestaña seleccionada
    document.getElementById(`tab-${indice}`).classList.add('activo');
    
    // Actualizar botones de navegación
    const btnTabs = document.querySelectorAll('.tab-btn');
    btnTabs.forEach(btn => btn.classList.remove('activo'));
    btnTabs[indice].classList.add('activo');
}

// Traducir
async function traducir() {
    const texto = document.getElementById('entrada-texto').value.trim();
    
    if (!texto) {
        alert('Por favor, escribe algo para traducir');
        return;
    }
    
    try {
        const response = await fetch('/api/traducir', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                texto: texto,
                idioma_origen: idiomaSeleccionado
            })
        });
        
        const datos = await response.json();
        
        if (response.ok && datos.exitoso) {
            textoActual.es = datos.es;
            textoActual.mam = datos.mam;
            textoActual.en = datos.en;
            
            document.getElementById('resultado-es').textContent = datos.es;
            document.getElementById('resultado-mam').textContent = datos.mam;
            document.getElementById('resultado-en').textContent = datos.en;
        } else {
            alert('Error: ' + (datos.error || 'Error desconocido'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error en la traducción: ' + error.message);
    }
}

// Reproducir audio
async function reproducirAudio(idioma) {
    const textosMap = {
        'es': textoActual.es,
        'mam': textoActual.mam,
        'en': textoActual.en
    };
    
    const texto = textosMap[idioma];
    
    if (!texto || texto === 'Escribe algo para traducir...') {
        alert('Realiza una traducción válida primero');
        return;
    }
    
    try {
        const response = await fetch('/api/audio', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                texto: texto,
                idioma: idioma
            })
        });
        
        if (response.ok) {
            // Verificar si es una advertencia de MAM
            const contentType = response.headers.get('content-type');
            if (contentType && contentType.includes('application/json')) {
                const datos = await response.json();
                if (datos.advertencia) {
                    alert(datos.advertencia);
                    // Reproducir en español automáticamente
                    await reproducirAudio('es');
                    return;
                }
            }
            
            // Crear un blob y reproducir el audio
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const audio = new Audio(url);
            audio.play();
        } else {
            const error = await response.json();
            alert('Error: ' + (error.error || 'Error desconocido'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al generar el audio: ' + error.message);
    }
}

// Mostrar créditos
async function mostrarCreditos() {
    try {
        const response = await fetch('/api/creditos');
        const datos = await response.json();
        
        document.getElementById('creditos-titulo').textContent = datos.titulo;
        document.getElementById('creditos-desarrollo').textContent = datos.desarrollado;
        document.getElementById('creditos-proposito').textContent = datos.proposito;
        document.getElementById('creditos-idiomas').textContent = datos.idiomas;
        document.getElementById('creditos-mensaje').textContent = datos.mensaje;
        
        document.getElementById('modal-creditos').style.display = 'block';
    } catch (error) {
        console.error('Error:', error);
        alert('Error al cargar los créditos');
    }
}


// Cerrar créditos
function cerrarCreditos() {
    document.getElementById('modal-creditos').style.display = 'none';
}

// Cerrar modal al hacer clic fuera
window.onclick = function(event) {
    const modal = document.getElementById('modal-creditos');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}
