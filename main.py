from flask import Flask, request, jsonify, send_from_directory, render_template
from ultralytics import YOLO
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import os, uuid, cv2, json, numpy as np

UPLOAD_FOLDER = 'static'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024 
MODEL_PATHS = {
    'nano': 'yolov8n.pt',
    'medium': 'yolov8m.pt',
    'license_plate': 'yolov8licenseplatebest700E.pt'
} 


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

#model = YOLO('yolov8m.pt') #or yolov8n.pt (nano, not that accurate but faster speeds), v8m better accuracy but slower
#model will be in upload()
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.errorhandler(RequestEntityTooLarge)
def handleLargeFile(error):
    return jsonify({'error': 'File is too large'}), 413

@app.route("/")
def index():
    return render_template('index.html', models = MODEL_PATHS.keys())

@app.route('/guide')
def guide():
    return render_template('guide.html')

@app.route("/upload", methods=["POST"])
def upload():
    model_chosen = request.form.get('model_chosen')
    model_path = MODEL_PATHS[model_chosen]
    model = YOLO(model_path)

    if 'images' not in request.files: #the necessity of this is questionable
        return jsonify({"error": "No file part"}), 400
    
    files = request.files.getlist('images')
    results_data = []
    for file in files:
        if file.filename == '' or not allowed_file(file.filename):
            continue
    
        extension = os.path.splitext(file.filename)[1]
        filename = secure_filename(f"{uuid.uuid4().hex}{extension}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        image_data = file.read()
        nparray = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)

        results = model(img)
        detections = [{
            'label': model.names[int(box.cls[0])],
            'confidence': round(float(box.conf[0]), 3),
            'bounding_box': [round(c,2) for c in box.xyxy[0].tolist()]
        }
        for box in results[0].boxes]

        annotation = results[0].plot()
        cv2.imwrite(filepath, annotation)

        print(json.dumps(detections, indent=2))
        
        results_data.append({
            'detections': detections,
            'image_url': f"/static/{filename}"
        })
    
    return jsonify(results_data)

@app.route('/static/<path:filename>')
def up_image(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

