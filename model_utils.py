"""تحميل الموديل، تجهيز الصورة، فحص الصور الغريبة، واتخاذ القرار."""
import json
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

from config import IMG_SIZE, MIN_SIDE, NORMAL_CONF_THRESHOLD, TYPE_CONF_THRESHOLD

BASE_DIR = Path(__file__).parent
MODEL_DIR = BASE_DIR / "model"
MODEL_PATH = MODEL_DIR / "fracture_model.keras"
CLASSES_PATH = MODEL_DIR / "class_names.json"
OOD_PATH = MODEL_DIR / "ood_stats.npz"
INFO_PATH = MODEL_DIR / "model_info.json"

KEYS = ["avulsion", "comminuted", "dislocation", "greenstick", "hairline",
        "impacted", "longitudinal", "oblique", "pathological", "spiral"]


def normalize_name(name: str) -> str:
    """'Spiral Fracture' / 'spiral' / 'not_fractured' -> مفتاح موحد."""
    n = "".join(ch for ch in name.lower() if ch.isalpha())
    if n in ("normal", "notfractured", "nofracture", "healthy"):
        return "normal"
    if n.startswith("other"):
        return "other"
    for key in KEYS:
        if key in n:
            return key
    return n


def missing_files() -> list:
    """أسماء الملفات الناقصة (الأربعة مطلوبين، وخصوصًا ood_stats عشان رفض الصور الغلط)."""
    required = [MODEL_PATH, CLASSES_PATH, OOD_PATH]
    return [p.name for p in required if not p.exists()]


def get_class_names() -> list:
    """أسماء التصنيفات من غير ما نحمّل TensorFlow."""
    if not CLASSES_PATH.exists():
        return []
    with open(CLASSES_PATH, encoding="utf-8") as f:
        return [normalize_name(c) for c in json.load(f)]


def load_model_info() -> dict:
    if not INFO_PATH.exists():
        return {}
    try:
        with open(INFO_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


@st.cache_resource(show_spinner=False)
def load_model_and_classes():
    """يتحمل مرة واحدة بس ويفضل في الذاكرة."""
    from tensorflow import keras  # استيراد متأخر عشان الصفحة تفتح أسرع

    model = keras.models.load_model(MODEL_PATH, compile=False)
    classes = get_class_names()
    gap = next(l for l in model.layers if isinstance(l, keras.layers.GlobalAveragePooling2D))
    feat_model = keras.Model(model.input, [model.output, gap.output])
    d = np.load(OOD_PATH)
    ood = (d["means"].astype("float64"), d["precision"].astype("float64"), float(d["threshold"]))
    return feat_model, classes, ood


def to_gray(image: Image.Image) -> Image.Image:
    """تحويل أي صورة لدرجات رمادي (لازم يطابق دالة to_gray في النوتبوك بالظبط)."""
    image = ImageOps.exif_transpose(image)
    if image.mode in ("I;16", "I", "F"):  # أشعة 16-bit
        a = np.asarray(image, dtype="float32")
        lo, hi = float(a.min()), float(a.max())
        a = (a - lo) / (hi - lo + 1e-6) * 255.0
        return Image.fromarray(a.astype("uint8"), "L")
    return image.convert("L")


def preprocess(image: Image.Image) -> np.ndarray:
    image = to_gray(image).resize(IMG_SIZE, Image.BILINEAR)
    arr = np.asarray(image, dtype="float32")[..., None]  # (224,224,1) بقيم 0..255
    return arr[None]                                      # (1,224,224,1)


def mahalanobis_min(feat: np.ndarray, means: np.ndarray, precision: np.ndarray) -> float:
    """أقل مسافة (Mahalanobis) بين الصورة ومتوسط أي تصنيف من تصنيفات التدريب."""
    diff = feat[None, :] - means
    return float((diff @ precision * diff).sum(axis=1).min())


def decide(probs: dict):
    """يرجع (الحالة، التصنيف الأعلى، ثقته).
    الحالات: fracture / other_fracture / no_fracture / fracture_unclear / unclear"""
    top = max(probs, key=probs.get)
    conf = probs[top]
    if top == "normal":
        status = "no_fracture" if conf >= NORMAL_CONF_THRESHOLD else "unclear"
    elif conf >= TYPE_CONF_THRESHOLD:
        status = "other_fracture" if top == "other" else "fracture"
    elif 1.0 - probs.get("normal", 0.0) >= 0.5:
        status = "fracture_unclear"
    else:
        status = "unclear"
    return status, top, conf


def predict_image(image: Image.Image) -> dict:
    """النتيجة دايمًا قاموس فيه status: rejected / fracture / other_fracture / no_fracture / fracture_unclear / unclear."""
    w, h = image.size
    if min(w, h) < MIN_SIDE:
        return {"status": "rejected", "reason": "too_small"}

    feat_model, classes, (means, precision, threshold) = load_model_and_classes()
    probs_arr, feats = feat_model.predict(preprocess(image), verbose=0)

    dist = mahalanobis_min(feats[0].astype("float64"), means, precision)
    if dist > threshold:
        return {"status": "rejected", "reason": "not_bone", "distance": dist, "threshold": threshold}

    probs = {c: float(p) for c, p in zip(classes, probs_arr[0])}
    status, top, conf = decide(probs)
    return {"status": status, "top": top, "conf": conf, "probs": probs}
