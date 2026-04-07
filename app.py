from flask import Flask, request, jsonify, render_template_string, send_file
import yt_dlp
import os
import json
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

# Directorio para guardar descargas
DOWNLOAD_DIR = '/app/downloads'
HISTORY_FILE = '/app/downloads/historial.json'

# Crear directorio si no existe
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Cargar historial
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Guardar historial
def save_history(history):
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, indent=2, ensure_ascii=False)

# Agregar al historial
def add_to_history(video_info):
    history = load_history()
    history.append(video_info)
    save_history(history)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Descargador Instagram 📸</title>
    <style>
        body { 
            font-family: Arial; 
            max-width: 900px; 
            margin: 50px auto; 
            padding: 20px; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        h1 { 
            color: white; 
            text-align: center;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .box { 
            background: white; 
            padding: 30px; 
            border-radius: 15px; 
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            margin-bottom: 30px;
        }
        input { 
            width: 100%; 
            padding: 15px; 
            margin: 15px 0; 
            border: 2px solid #ddd; 
            border-radius: 8px; 
            font-size: 16px;
            box-sizing: border-box;
        }
        button { 
            background: linear-gradient(135deg, #E1306C, #C13584); 
            color: white; 
            padding: 15px 30px; 
            border: none; 
            border-radius: 8px; 
            font-size: 16px; 
            cursor: pointer; 
            width: 100%;
            margin: 10px 0;
            font-weight: bold;
        }
        button:hover { 
            opacity: 0.9;
            transform: translateY(-2px);
        }
        .result { 
            margin-top: 20px; 
            padding: 20px; 
            background: #f8f9fa; 
            border-radius: 8px; 
            border-left: 5px solid #E1306C;
        }
        .history-item {
            background: #f8f9fa;
            padding: 15px;
            margin: 10px 0;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }
        .history-item h4 {
            margin: 0 0 10px 0;
            color: #333;
        }
        .history-item p {
            margin: 5px 0;
            color: #666;
            font-size: 14px;
        }
        .download-link {
            display: inline-block;
            background: #28a745;
            color: white;
            padding: 8px 15px;
            border-radius: 5px;
            text-decoration: none;
            margin-top: 10px;
        }
        .nav-tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        .nav-tab {
            flex: 1;
            padding: 12px;
            background: #e0e0e0;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
        }
        .nav-tab.active {
            background: linear-gradient(135deg, #E1306C, #C13584);
            color: white;
        }
        .section {
            display: none;
        }
        .section.active {
            display: block;
        }
    </style>
</head>
<body>
    <h1>📸 Descargador de Videos Instagram</h1>
    
    <div class="box">
        <div class="nav-tabs">
            <button class="nav-tab active" onclick="showSection('download')">⬇️ Descargar</button>
            <button class="nav-tab" onclick="showSection('history')">📋 Historial</button>
        </div>
        
        <!-- Sección Descargar -->
        <div id="download-section" class="section active">
            <input type="text" id="url" placeholder="Pega aquí el enlace de Instagram (Reels, Post, IGTV)...">
            <button onclick="download()">📥 Descargar Video</button>
            <div id="result"></div>
        </div>
        
        <!-- Sección Historial -->
        <div id="history-section" class="section">
            <button onclick="loadHistory()">🔄 Actualizar Historial</button>
            <div id="history-list"></div>
        </div>
    </div>
    
    <script>
        function showSection(section) {
            document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
            document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
            
            if (section === 'download') {
                document.getElementById('download-section').classList.add('active');
                document.querySelectorAll('.nav-tab')[0].classList.add('active');
            } else {
                document.getElementById('history-section').classList.add('active');
                document.querySelectorAll('.nav-tab')[1].classList.add('active');
                loadHistory();
            }
        }
        
        async function download() {
            const url = document.getElementById('url').value.trim();
            const resDiv = document.getElementById('result');
            
            if (!url.includes('instagram.com')) {
                resDiv.innerHTML = '<div class="result" style="border-left-color: #dc3545;">⚠️ Por favor ingresa un enlace válido de Instagram.</div>';
                return;
            }
            
            resDiv.innerHTML = '<div class="result">⏳ Descargando video...</div>';
            
            try {
                const response = await fetch('/download', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({url: url})
                });
                const data = await response.json();
                
                if (data.success) {
                    resDiv.innerHTML = '<div class="result" style="border-left-color: #28a745;">' +
                        '<h3>✅ ¡Descarga Exitosa!</h3>' +
                        '<p><strong>Título:</strong> ' + data.title + '</p>' +
                        '<p><strong>Usuario:</strong> ' + data.uploader + '</p>' +
                        '<p><strong>Fecha:</strong> ' + data.timestamp + '</p>' +
                        '<a href="/downloads/' + data.filename + '" class="download-link" download>💾 Descargar Archivo</a>' +
                        '</div>';
                } else {
                    resDiv.innerHTML = '<div class="result" style="border-left-color: #dc3545;">❌ Error: ' + data.error + '</div>';
                }
            } catch (e) {
                resDiv.innerHTML = '<div class="result" style="border-left-color: #dc3545;">❌ Error de conexión: ' + e.message + '</div>';
            }
        }
        
        async function loadHistory() {
            const historyDiv = document.getElementById('history-list');
            historyDiv.innerHTML = '<p>Cargando historial...</p>';
            
            try {
                const response = await fetch('/history');
                const data = await response.json();
                
                if (data.length === 0) {
                    historyDiv.innerHTML = '<p style="text-align: center; color: #999;">No hay descargas registradas</p>';
                    return;
                }
                
                let html = '<h3>📋 Historial de Descargas (' + data.length + ')</h3>';
                data.slice().reverse().forEach((item, index) => {
                    html += '<div class="history-item">' +
                        '<h4>' + (index + 1) + '. ' + item.title.substring(0, 80) + '...</h4>' +
                        '<p><strong>Usuario:</strong> ' + item.uploader + '</p>' +
                        '<p><strong>Fecha:</strong> ' + item.timestamp + '</p>' +
                        '<p><strong>URL:</strong> <a href="' + item.url + '" target="_blank">Ver original</a></p>' +
                        '</div>';
                });
                historyDiv.innerHTML = html;
            } catch (e) {
                historyDiv.innerHTML = '<p style="color: #dc3545;">Error cargando historial: ' + e.message + '</p>';
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@app.route('/download', methods=['POST'])
def download():
    try:
        url = request.json.get('url', '')
        if not url or 'instagram.com' not in url:
            return jsonify({'success': False, 'error': 'URL no válida de Instagram'})
        
        # Configuración de yt-dlp para descargar
        ydl_opts = {
            'outtmpl': DOWNLOAD_DIR + '/%(title)s.%(ext)s',
            'format': 'best',
            'quiet': True,
            'no_warnings': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            
            # Agregar al historial
            add_to_history({
                'title': info.get('title', 'Sin título'),
                'uploader': info.get('uploader', 'Desconocido'),
                'url': url,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'filename': os.path.basename(filename)
            })
            
            return jsonify({
                'success': True,
                'title': info.get('title', 'Sin título'),
                'uploader': info.get('uploader', 'Desconocido'),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'filename': os.path.basename(filename)
            })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/history')
def get_history():
    return jsonify(load_history())

@app.route('/downloads/<path:filename>')
def download_file(filename):
    return send_file(os.path.join(DOWNLOAD_DIR, filename), as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)