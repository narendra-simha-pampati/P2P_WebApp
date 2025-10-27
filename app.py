from flask import Flask, render_template, request, send_from_directory, redirect, url_for
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Shared folder where all uploaded files are stored
SHARED_FOLDER = os.path.join(os.getcwd(), 'shared_files')
os.makedirs(SHARED_FOLDER, exist_ok=True)

# Allow all devices in local network to access
app.config['UPLOAD_FOLDER'] = SHARED_FOLDER

@app.route('/')
def index():
    files = os.listdir(SHARED_FOLDER)
    return render_template('index.html', files=files)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part in the request", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    filename = secure_filename(file.filename)
    file.save(os.path.join(SHARED_FOLDER, filename))
    return redirect(url_for('index'))

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(SHARED_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    # host='0.0.0.0' makes it visible to other devices in LAN
    app.run(host='0.0.0.0', port=5050, debug=True)


