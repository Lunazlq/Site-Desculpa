from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from werkzeug.utils import secure_filename
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/', methods=['GET'])    
def index():
    return render_template('index.html')


@app.route('/send', methods=['POST'])
def send():
    nome = request.form.get('nome', '').strip()
    tom = request.form.get('tom', 'sincero')
    mensagem = request.form.get('mensagem', '').strip()

    imagem_url = None
    file = request.files.get('imagem')
    if file and file.filename != '' and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        imagem_url = url_for('static', filename=f'uploads/{filename}')

    # Se preferir, aqui dá pra salvar dados em DB ou enviar email
    return render_template('result.html', nome=nome, tom=tom, mensagem=mensagem, imagem_url=imagem_url)


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
