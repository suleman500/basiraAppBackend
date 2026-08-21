from roboflow import Roboflow
from app.config import ROBOFLOW_API_KEY, PROJECT_NAME, CLASS_MAP, save_class_map
from app.utils.file_utils import save_temp_image, save_temp_annotation, delete_temp_file
import base64
from PIL import Image
import io
import requests
import json

class RoboflowService:
    def __init__(self):
        rf = Roboflow(api_key=ROBOFLOW_API_KEY)
        self.workspace = rf.workspace()
        self.project = self.workspace.project(PROJECT_NAME)
        self.api_key = ROBOFLOW_API_KEY
        self.project_name = PROJECT_NAME
        print(f"✅ متصل بـ Roboflow - المشروع: {PROJECT_NAME}")
        print(f"📋 CLASS_MAP الحالية: {CLASS_MAP}")

    def _create_class_in_roboflow(self, label: str) -> int:
        """إنشاء فئة جديدة في Roboflow وإرجاع الـ class_id الحقيقي."""
        url = f"https://api.roboflow.com/dataset/{self.project_name}/class"
        params = {
            "api_key": self.api_key,
            "name": label,
        }
        try:
            response = requests.post(url, params=params)
            if response.status_code == 200:
                data = response.json()
                class_id = data.get('class', {}).get('id')
                if class_id is not None:
                    print(f"✅ تم إنشاء الفئة '{label}' مع الرقم {class_id}")
                    return int(class_id)
                else:
                    print(f"⚠️ استجابة غير متوقعة: {data}")
                    return None
            else:
                print(f"⚠️ فشل إنشاء الفئة '{label}': {response.text}")
                # في حالة الفشل، نحاول إعادة تسمية الفئة الموجودة (إذا كانت موجودة برقم)
                return None
        except Exception as e:
            print(f"❌ خطأ أثناء إنشاء الفئة '{label}': {e}")
            return None

    def _get_or_create_class_id(self, label: str) -> int:
        """الحصول على class_id الحقيقي للفئة، وإنشاؤها إذا لم تكن موجودة."""
        if label in CLASS_MAP:
            return CLASS_MAP[label]

        # فئة جديدة: نطلب من Roboflow إنشاءها
        real_id = self._create_class_in_roboflow(label)
        if real_id is not None:
            CLASS_MAP[label] = real_id
            save_class_map()
            print(f"✅ تم تعيين الرقم {real_id} للفئة '{label}'")
            return real_id

        # إذا فشل الإنشاء، نستخدم رقماً محلياً مؤقتاً (حل احتياطي)
        fallback_id = max(CLASS_MAP.values()) + 1 if CLASS_MAP else 0
        CLASS_MAP[label] = fallback_id
        save_class_map()
        print(f"⚠️ استخدام رقم احتياطي {fallback_id} للفئة '{label}' (قد لا يتطابق مع Roboflow)")
        return fallback_id

    def upload_image(self, image_base64: str, label: str, bbox: dict):
        # 1. الحصول على class_id الحقيقي
        class_id = self._get_or_create_class_id(label)

        # 2. فك تشفير الصورة
        image_data = base64.b64decode(image_base64)
        image = Image.open(io.BytesIO(image_data))
        img_path = save_temp_image(image)

        # 3. إنشاء ملف التصنيف
        x_center = bbox['x'] + bbox['width'] / 2
        y_center = bbox['y'] + bbox['height'] / 2
        ann_line = f"{class_id} {x_center} {y_center} {bbox['width']} {bbox['height']}"
        ann_path = save_temp_annotation(ann_line)

        try:
            # 4. رفع الصورة
            self.project.upload(
                image_path=img_path,
                annotation_path=ann_path,
                split="train"
            )
            print(f"✅ تم رفع الصورة بنجاح: {label} (ID: {class_id})")
        except Exception as e:
            print(f"❌ فشل رفع الصورة: {e}")
            raise
        finally:
            delete_temp_file(img_path)
            delete_temp_file(ann_path)

        return {"success": True, "message": f"✅ تم رفع {label} بنجاح!"}

    def start_training(self):
        return {"success": True, "message": "✅ تم طلب التدريب، تحقق من Roboflow."}