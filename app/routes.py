from flask import Blueprint, render_template, request, jsonify, send_from_directory, current_app
import os
from werkzeug.utils import secure_filename
from app.processor import ScheduleProcessor

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/upload', methods=['POST'])
def upload_file():
    if 'files' not in request.files:
        return jsonify({'error': 'No files part'}), 400
    files = request.files.getlist('files')
    if not files or files[0].filename == '':
        return jsonify({'error': 'No selected files'}), 400

    uploaded_paths = []
    for file in files:
        if file and file.filename:
            filename = secure_filename(file.filename)
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            uploaded_paths.append(file_path)

    return jsonify({'message': f'{len(uploaded_paths)} files uploaded successfully', 'files': [os.path.basename(p) for p in uploaded_paths]})

@bp.route('/generate_schedule', methods=['POST'])
def generate_schedule():
    upload_dir = current_app.config['UPLOAD_FOLDER']
    generated_dir = current_app.config['GENERATED_FOLDER']

    # Create output directory if it doesn't exist
    os.makedirs(generated_dir, exist_ok=True)

    # Get list of uploaded files
    uploaded_files = []
    for filename in os.listdir(upload_dir):
        filepath = os.path.join(upload_dir, filename)
        if os.path.isfile(filepath):
            uploaded_files.append(filepath)

    if not uploaded_files:
        return jsonify({'error': 'No files uploaded to process'}), 400

    # Process files and extract data
    processor = ScheduleProcessor()
    all_rows = []
    for file_path in uploaded_files:
        rows = processor.process_file(file_path)
        all_rows.extend(rows)

    if not all_rows:
        return jsonify({'error': 'No data could be extracted from uploaded files. Please check file format.'}), 400

    # Generate CBME materials in the output folder
    try:
        outputs = processor.generate_cbme_materials(all_rows, generated_dir)

        if outputs:
            # Return details of generated files
            response_data = {
                'message': 'CBME materials generated successfully!',
                'files_generated': {
                    'excel_file': os.path.basename(outputs[0]) if len(outputs) > 0 else None,
                    'lesson_plans_dir': os.path.basename(outputs[1]) if len(outputs) > 1 else None,
                    'handouts_dir': os.path.basename(outputs[2]) if len(outputs) > 2 else None
                },
                'download_urls': {
                    'excel': f'/download/{os.path.basename(outputs[0])}' if len(outputs) > 0 else None
                },
                'faculty_count': len(set([row[5] for row in all_rows if len(row) > 5])),
                'topics_processed': len(all_rows)
            }
            return jsonify(response_data)
        else:
            return jsonify({'error': 'Failed to generate CBME materials'}), 500
    except Exception as e:
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

@bp.route('/download/<filename>')
def download_file(filename):
    generated_dir = current_app.config['GENERATED_FOLDER']
    return send_from_directory(generated_dir, filename)
