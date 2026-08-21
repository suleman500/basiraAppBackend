from flask import request, jsonify, Blueprint

main_bp = Blueprint('main', __name__)
roboflow_service = None

@main_bp.route('/upload', methods=['POST'])
def upload_image():
    data = request.json
    print(f"📥 Received data: {data.keys() if data else 'None'}")

    # استقبال البيانات بالتنسيق الجديد (مع annotations)
    image_base64 = data.get('image')
    annotations = data.get('annotations', [])

    if not image_base64 or not annotations:
        return jsonify({"error": "Missing image or annotations"}), 400

    # استخراج البيانات من أول annotation
    annotation = annotations[0]
    label = annotation.get('label')
    bbox = {
        'x': annotation.get('x'),
        'y': annotation.get('y'),
        'width': annotation.get('width'),
        'height': annotation.get('height'),
    }

    # التحقق من صحة البيانات
    if not all([label, bbox['x'] is not None, bbox['y'] is not None,
                bbox['width'] is not None, bbox['height'] is not None]):
        return jsonify({"error": "Missing label or bbox coordinates"}), 400

    try:
        result = roboflow_service.upload_image(image_base64, label, bbox)
        return jsonify(result)
    except Exception as e:
        print(f"❌ ERROR in upload_image: {e}")
        return jsonify({"error": str(e)}), 500

@main_bp.route('/train', methods=['POST'])
def start_training():
    try:
        result = roboflow_service.start_training()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@main_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})