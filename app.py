import os
import sys
from flask import Flask, send_from_directory, jsonify, request, send_file

# Add cmo_engine to path to allow importing config and generators
sys.path.append(os.path.join(os.path.dirname(__file__), 'cmo_engine'))

from run_cmo_agent import generate_brand_bible, generate_marketing_content
from generate_docx import build_docx
from config import BUSINESS_PROFILE

app = Flask(__name__, static_folder='website', static_url_path='')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/profile', methods=['GET'])
def get_profile():
    return jsonify(BUSINESS_PROFILE)

@app.route('/api/generate-bible', methods=['POST'])
def api_generate_bible():
    data = request.json or {}
    api_key = data.get('api_key') or None
    try:
        bible = generate_brand_bible(api_key=api_key)
        return jsonify({"success": True, "bible": bible})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/generate-content', methods=['POST'])
def api_generate_content():
    data = request.json or {}
    api_key = data.get('api_key') or None
    try:
        content = generate_marketing_content(api_key=api_key)
        return jsonify({"success": True, "content": content})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/download-docx', methods=['POST'])
def api_download_docx():
    data = request.json or {}
    api_key = data.get('api_key') or None
    
    try:
        bible = generate_brand_bible(api_key=api_key)
        content = generate_marketing_content(api_key=api_key)
        
        # Add profile details
        content["whatsapp_number"] = BUSINESS_PROFILE["whatsapp_number"]
        content["telegram_bot_username"] = BUSINESS_PROFILE["telegram_bot_username"]
        
        filename = "AI_Creators_Arena_Week_6_Submission.docx"
        filepath = os.path.join(os.path.dirname(__file__), filename)
        
        build_docx(bible, content, filepath)
        
        return send_file(filepath, as_attachment=True, download_name=filename)
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    print("AI Marketing Engine Suite Flask Server is running on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
