import os
from flask import Blueprint, render_template, request, jsonify, session, current_app
from werkzeug.utils import secure_filename
from .utils import extract_text, get_ai_response

main = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@main.route('/')
def home():
    session.clear() # Start fresh on reload
    return render_template('index.html')

@main.route('/upload', methods=['POST'])
def upload_file():
    if 'resume' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['resume']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Save temporarily
        upload_folder = os.path.join(current_app.root_path, 'static/uploads')
        os.makedirs(upload_folder, exist_ok=True)
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)
        
        # Extract text
        text = extract_text(filepath, filename.split('.')[-1].lower())
        
        if text:
            # Store resume text in session context
            session['resume_text'] = text
            session['filename'] = filename
            return jsonify({"message": f"Resume '{filename}' uploaded successfully! I have read it. What would you like to know?", "success": True})
        else:
            return jsonify({"error": "Could not extract text from file."}), 500
            
    return jsonify({"error": "Invalid file type. Please upload PDF or DOCX."}), 400

@main.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_msg = data.get('message', '')
    
    if not user_msg:
        return jsonify({"response": "Please type a message."})
    
    resume_context = session.get('resume_text', '')
    
    # Get response from AI logic
    response = get_ai_response(user_msg, resume_context)
    
    return jsonify({"response": response})
