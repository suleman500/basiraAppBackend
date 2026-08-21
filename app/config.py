import os
import json

# 🔑 ضع مفتاحك هنا (من Roboflow)
ROBOFLOW_API_KEY = "d6KGQLtLrWc10bPeUFxI"  # ✅ مفتاحك الصحيح
PROJECT_NAME = "furniture-detection-uwfcn"  # ✅ اسم المشروع الصحيح

# خريطة لتحويل اسم الفئة إلى رقم (class_id)
CLASS_MAP = {
    "sofa": 0,
    "table": 1,
    "chair": 2,
    "bed": 3,
    "person": 4,
    "car": 5,
    "bottle": 6,
    "book": 7,
    "laptop": 8,
    "tv": 9,
    "couch": 10,
}

# إعدادات الخادم
HOST = "0.0.0.0"
PORT = 5000
DEBUG = True

# ============================================================
# حفظ وتحميل CLASS_MAP في ملف محلي (لتفادي فقدان البيانات عند إعادة التشغيل)
# ============================================================
CLASS_MAP_FILE = "class_map.json"

def load_class_map():
    """تحميل CLASS_MAP من ملف class_map.json إذا كان موجوداً."""
    if os.path.exists(CLASS_MAP_FILE):
        try:
            with open(CLASS_MAP_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"⚠️ فشل تحميل class_map.json: {e}")
            return {}
    return {}

def save_class_map():
    """حفظ CLASS_MAP إلى ملف class_map.json."""
    try:
        with open(CLASS_MAP_FILE, 'w', encoding='utf-8') as f:
            json.dump(CLASS_MAP, f, ensure_ascii=False, indent=2)
        print(f"✅ تم حفظ CLASS_MAP في {CLASS_MAP_FILE}")
    except Exception as e:
        print(f"❌ فشل حفظ CLASS_MAP: {e}")

# ✅ الآن CLASS_MAP معرفة، يمكننا تحديثها
CLASS_MAP.update(load_class_map())