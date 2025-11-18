from flask import Blueprint, render_template, request, current_app, jsonify, send_file
import os
from werkzeug.utils import secure_filename

bp = Blueprint('routes', __name__)

@bp.route('/')
def index():
    return render_template('admin/dashboard.html')

@bp.route('/ocr/list')
def ocr_list():
    # Placeholder: load OCR jobs from DB
    jobs = []
    return render_template('admin/ocr_list.html', jobs=jobs)

@bp.route('/ocr/upload', methods=['POST'])
def ocr_upload():
    f = request.files.get('file')
    if not f:
        return jsonify({'error': 'no file'}), 400
    filename = secure_filename(f.filename)
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    filepath = os.path.join(upload_folder, filename)
    f.save(filepath)
    # Here you would enqueue OCR job (Celery/RQ)
    return jsonify({'status': 'ok', 'path': filepath}), 200

@bp.route('/ocr/download/<path:filename>')
def ocr_download(filename):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    path = os.path.join(upload_folder, filename)
    if not os.path.exists(path):
        return jsonify({'error': 'not found'}), 404
    return send_file(path, as_attachment=True)
