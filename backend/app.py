from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from ultralytics import YOLO
import cv2
import numpy as np
import tempfile
import os
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize YOLO model (will download if not present)
try:
    model = YOLO("yolov8n.pt")
    logger.info("YOLOv8 model loaded successfully")
    logger.info(f"Model classes: {model.names}")
except Exception as e:
    logger.error(f"Failed to load YOLO model: {e}")
    model = None

def draw_detections(img, results):
    """Draw bounding boxes and labels on the image."""
    annotated_img = img.copy()
    boxes = results[0].boxes
    if boxes is None:
        return annotated_img

    # Colors for different classes (BGR)
    colors = [
        (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0),
        (255, 0, 255), (0, 255, 255), (128, 0, 128), (255, 165, 0),
        (0, 128, 255), (128, 255, 0)
    ]

    xyxy = boxes.xyxy.cpu().numpy()
    conf = boxes.conf.cpu().numpy()
    cls = boxes.cls.cpu().numpy().astype(int)

    for box, confidence, class_id in zip(xyxy, conf, cls):
        x1, y1, x2, y2 = map(int, box)
        class_name = model.names[class_id]
        color = colors[class_id % len(colors)]

        # Draw bounding box
        cv2.rectangle(annotated_img, (x1, y1), (x2, y2), color, 2)

        # Label text with confidence
        label = f"{class_name}: {confidence:.2f}"
        (text_width, text_height), baseline = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        cv2.rectangle(annotated_img, (x1, y1 - text_height - 10), (x1 + text_width, y1), color, -1)
        cv2.putText(annotated_img, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

        logger.info(f"Detected: {class_name} with confidence {confidence:.2f}")

    return annotated_img

@app.route('/detect', methods=['POST'])
def detect():
    try:
        if model is None:
            return jsonify({'error': 'YOLO model not loaded'}), 500

        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400

        img_bytes = file.read()
        if len(img_bytes) == 0:
            return jsonify({'error': 'Empty image file'}), 400

        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if img is None:
            return jsonify({'error': 'Invalid image format'}), 400

        logger.info(f"Processing image of shape: {img.shape}")

        # Run detection with confidence threshold 0.25 for faster processing
        results = model(img, conf=0.25, verbose=False)

        # Draw detections on image
        annotated = draw_detections(img, results)

        # Use lower quality for faster encoding during real-time detection
        success, buffer = cv2.imencode('.jpg', annotated, [cv2.IMWRITE_JPEG_QUALITY, 70])
        if not success:
            return jsonify({'error': 'Failed to encode image'}), 500

        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
        temp_file.write(buffer)
        temp_file.close()

        detections = results[0].boxes
        if detections is not None:
            logger.info(f"Detected {len(detections)} objects")
        else:
            logger.info("No objects detected")

        return send_file(temp_file.name, mimetype='image/jpeg', as_attachment=False, download_name='detected.jpg')

    except Exception as e:
        logger.error(f"Error in detection: {str(e)}")
        return jsonify({'error': f'Detection failed: {str(e)}'}), 500

    finally:
        try:
            if 'temp_file' in locals():
                os.unlink(temp_file.name)
        except:
            pass

@app.route('/download', methods=['POST'])
def download():
    """Endpoint for manual capture downloads with higher quality"""
    try:
        if model is None:
            return jsonify({'error': 'YOLO model not loaded'}), 500

        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400

        img_bytes = file.read()
        if len(img_bytes) == 0:
            return jsonify({'error': 'Empty image file'}), 400

        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if img is None:
            return jsonify({'error': 'Invalid image format'}), 400

        logger.info(f"Processing download image of shape: {img.shape}")

        # Run detection with higher confidence for download quality
        results = model(img, conf=0.3, verbose=False)

        # Draw detections on image
        annotated = draw_detections(img, results)

        # Use higher quality for download
        success, buffer = cv2.imencode('.jpg', annotated, [cv2.IMWRITE_JPEG_QUALITY, 95])
        if not success:
            return jsonify({'error': 'Failed to encode image'}), 500

        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
        temp_file.write(buffer)
        temp_file.close()

        detections = results[0].boxes
        if detections is not None:
            logger.info(f"Download: Detected {len(detections)} objects")
        else:
            logger.info("Download: No objects detected")

        # Generate filename with timestamp
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'yolo_detection_{timestamp}.jpg'

        return send_file(temp_file.name, mimetype='image/jpeg', as_attachment=True, download_name=filename)

    except Exception as e:
        logger.error(f"Error in download: {str(e)}")
        return jsonify({'error': f'Download failed: {str(e)}'}), 500

    finally:
        try:
            if 'temp_file' in locals():
                os.unlink(temp_file.name)
        except:
            pass

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'message': 'YOLOv8 detection service is running'
    })

@app.route('/model-info', methods=['GET'])
def model_info():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    try:
        return jsonify({
            'model_type': 'YOLOv8n',
            'classes': model.names,
            'num_classes': len(model.names)
        })
    except Exception as e:
        return jsonify({'error': f'Failed to get model info: {str(e)}'}), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413

@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
    logger.info("Starting YOLOv8 detection server...")
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)