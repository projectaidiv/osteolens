"""OsteoLens — شغّله بالأمر:  streamlit run app.py"""
import base64
import hashlib
import html
import io
from datetime import date

import streamlit as st
from PIL import Image

from fracture_info import INFO, KEYS, age_group, heal_range
from model_utils import get_class_names, load_model_info, missing_files, predict_image
from translations import TEXTS
from ui import build_css, logo

st.set_page_config(page_title="OsteoLens", page_icon="🦴", layout="wide", initial_sidebar_state="collapsed")

# ---------------- اللغة ----------------
if "lang_choice" not in st.session_state:
    st.session_state["lang_choice"] = "العربية"

head_logo, head_lang = st.columns([4, 1.3])
with head_lang:
    st.radio("lang", ["العربية", "English"], horizontal=True, key="lang_choice", label_visibility="collapsed")
lang = "ar" if st.session_state["lang_choice"] == "العربية" else "en"
t = TEXTS[lang]
st.markdown(build_css(lang), unsafe_allow_html=True)
with head_logo:
    st.markdown(
        f"<div class='topbar'>{logo(54)}<div><div class='brand-name'>Osteo<b>Lens</b></div>"
        f"<div class='brand-tag'>{t['tagline']}</div></div></div>",
        unsafe_allow_html=True,
    )

esc = html.escape
GROUP_LABEL = {"child": t["group_child"], "adult": t["group_adult"], "senior": t["group_senior"]}
COLORS = {"fracture": "#C8442F", "no_fracture": "#1E8E5A", "fracture_unclear": "#C9831A", "unclear": "#476B8F"}


def card(title, body_html):
    return f"<div class='cardx'><h4>{esc(title)}</h4>{body_html}</div>"


def ul(items):
    return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>"


def name_of(key):
    return INFO.get(key, {}).get(lang, {}).get("name", key)


# ---------------- بطاقات معلومات الكسر (بتتستخدم في النتيجة والمكتبة والتقرير) ----------------
def info_cards(key, age=None):
    """قايمة (عنوان، HTML) لمعلومات نوع الكسر، مضبوطة على السن لو اتحدد."""
    d = INFO[key][lang]
    cards = [
        (t["s_what"], f"<p>{esc(d['what'])}</p>"),
        (t["s_common"], f"<p>{esc(d['common'])}</p>"),
        (t["s_causes"], ul(d["causes"])),
        (t["s_prevent"], ul(d["prevention"])),
    ]
    group = age_group(age) if age is not None else None
    rows = ""
    for g in ("child", "adult", "senior"):
        a, b = heal_range(key, g)
        me = " class='me'" if g == group else ""
        rows += f"<tr{me}><td>{esc(GROUP_LABEL[g])}</td><td>{esc(t['weeks'].format(a=a, b=b))}</td></tr>"
    big = ""
    if group:
        a, b = heal_range(key, group)
        big = (f"<div style='font-size:.85rem;color:#6B7A8C'>{esc(t['heal_for'])}</div>"
               f"<div class='heal-big'>{esc(t['weeks'].format(a=a, b=b))}</div>")
    cards.append((t["s_heal"], f"{big}<table class='heal-tbl'>{rows}</table>"
                               f"<p style='font-size:.82rem;color:#6B7A8C;margin-top:8px'>{esc(t['heal_disclaimer'])}</p>"))
    cards.append((t["s_treat"], f"<p>{esc(d['treatment'])}</p>"))
    if group:
        note = t["age_note_" + group]
        if key == "greenstick" and age >= 18:
            note += " " + t["note_greenstick_adult"]
        if key == "pathological" and age <= 17:
            note += " " + t["note_pathological_child"]
        cards.append((t["s_age_note"], f"<p>{esc(note)}</p>"))
    return cards


def prob_bars(probs):
    any_fx = 1.0 - probs.get("normal", 0.0)
    rows = (f"<p style='margin:0 0 8px;font-size:.92rem'>{esc(t['any_fracture_prob'])}: "
            f"<b style='color:#12263F'>{any_fx*100:.0f}%</b></p>")
    for k, p in sorted(probs.items(), key=lambda kv: -kv[1]):
        rows += (f"<div class='pbar'><div class='n'>{esc(name_of(k))}</div>"
                 f"<div class='b'><span style='width:{p*100:.1f}%;background:{'#1E8E5A' if k=='normal' else '#12263F'}'></span></div>"
                 f"<div class='p'>{p*100:.0f}%</div></div>")
    return rows


def hero(res):
    s = res["status"]
    if s == "rejected":
        cls, k, v = "rejected", t["res_rejected"], t["not_bone"] if res["reason"] == "not_bone" else t["too_small"]
        return f"<div class='hero {cls}'><div class='k'>{esc(t['result_title'])}</div><div class='v'>{esc(k)}</div><div class='d'>{esc(v)}</div></div>"
    conf = f"{t['conf']}: {res['conf']*100:.0f}%"
    if s == "fracture":
        cls, k, v, d = "fracture", t["res_fracture"], name_of(res["top"]), conf
    elif s == "other_fracture":
        cls, k, v, d = "fracture", t["res_other_fracture"], name_of("other"), conf + " — " + t["other_fracture_msg"]
    elif s == "no_fracture":
        cls, k, v, d = "ok", t["res_no_fracture"], name_of("normal"), conf
    elif s == "fracture_unclear":
        cls, k, v, d = "warn", t["res_fracture_unclear"], t["res_fracture_unclear"], t["fracture_unclear_msg"]
    else:
        cls, k, v, d = "warn", t["res_unclear"], t["res_unclear"], t["unclear_msg"]
    return (f"<div class='hero {cls}'><div class='k'>{esc(k)}</div>"
            f"<div class='v'>{esc(v)}</div><div class='d'>{esc(d)}</div></div>")


def patient_chips(name, age):
    return (f"<div class='pt'><span class='chip'>{esc(t['patient_label'])}: <b>{esc(name)}</b></span>"
            f"<span class='chip'>{esc(t['age_label'])}: <b>{age} {esc(t['years'])}</b></span>"
            f"<span class='chip'>{esc(t['date_label'])}: <b>{date.today().isoformat()}</b></span></div>")


# ---------------- تقرير HTML للتنزيل (مفيش حاجة بتتحفظ على السيرفر) ----------------
def build_report(res, name, age, img_b64):
    body = hero(res) + patient_chips(name, age)
    cards = []
    if res["status"] == "fracture":
        cards = info_cards(res["top"], age)
    elif res["status"] == "no_fracture":
        cards = [(t["s_what"], f"<p>{esc(INFO['normal'][lang]['note'])}</p>")]
    if "probs" in res:
        cards.append((t["probs_title"], prob_bars(res["probs"])))
    body += "".join(card(a, b) for a, b in cards)
    body += f"<div class='disc'>{esc(t['disclaimer'])}</div>"
    css = build_css(lang).replace("#MainMenu", ".x")
    direction = "rtl" if lang == "ar" else "ltr"
    return (f"<!doctype html><html lang='{lang}' dir='{direction}'><head><meta charset='utf-8'>"
            f"<title>{esc(t['report_title'])}</title>{css}"
            f"<style>body{{max-width:820px;margin:24px auto;padding:0 16px;direction:{direction};}}</style></head><body>"
            f"<div class='topbar'>{logo(48)}<div><div class='brand-name'>Osteo<b>Lens</b></div>"
            f"<div class='brand-tag'>{esc(t['report_title'])}</div></div></div>"
            f"<img src='data:image/jpeg;base64,{img_b64}' style='max-width:260px;border-radius:12px;border:1px solid #E3E8EF;margin-bottom:12px'/>"
            f"{body}</body></html>").encode("utf-8")


def thumb_b64(image):
    im = image.convert("RGB")
    im.thumbnail((520, 520))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82)
    return base64.b64encode(buf.getvalue()).decode()


# ---------------- تبويب التحليل ----------------
def analyze_tab():
    miss = missing_files()
    if miss:
        st.error(t["model_missing"] + "  " + " , ".join(miss))
        return

    left, right = st.columns([1, 1.2], gap="large")
    with left:
        st.markdown(f"<div class='sec-title'>{t['step1']}</div>", unsafe_allow_html=True)
        name = st.text_input(t["patient_name"], max_chars=60, key="pname")
        age = st.number_input(t["patient_age"], min_value=0, max_value=120, value=None, step=1, key="page")
        st.markdown(f"<div class='sec-title'>{t['step2']}</div>", unsafe_allow_html=True)
        up = st.file_uploader(t["upload_label"], type=["jpg", "jpeg", "png"], help=t["upload_hint"], key="xray")
        image, data = None, None
        if up is not None:
            data = up.getvalue()
            try:
                image = Image.open(io.BytesIO(data))
                image.load()
                st.image(image, width=300)
            except Exception:
                st.error(t["bad_image"])
                image = None
        go = st.button(t["analyze_btn"], type="primary", use_container_width=True)

    sig = None
    if data is not None and age is not None:
        sig = hashlib.md5(data + (name or "").strip().encode() + str(int(age)).encode()).hexdigest()

    if go:
        missing = [t[k] for k, ok in (("f_name", bool((name or "").strip())), ("f_age", age is not None),
                                     ("f_image", image is not None)) if not ok]
        if missing:
            with left:
                st.warning(t["need_fields"].format(fields=" / ".join(missing)))
        else:
            with right, st.spinner(t["analyzing"]):
                try:
                    res = predict_image(image)
                except Exception as e:  # مشكلة تحميل/تشغيل الموديل
                    with right:
                        st.error(t["load_error"])
                        st.exception(e)
                    return
            st.session_state["result"] = {"sig": sig, "res": res, "name": name.strip(), "age": int(age),
                                          "b64": thumb_b64(image)}

    # النتيجة بتفضل ظاهرة طول ما المدخلات زي ما هي (حتى لو ضغط تحميل التقرير)
    saved = st.session_state.get("result")
    with right:
        st.markdown(f"<div class='sec-title'>{t['result_title']}</div>", unsafe_allow_html=True)
        if not saved or saved["sig"] != sig:
            st.markdown(
                f"<div class='ph'><div style='font-size:2.2rem'>🩻</div><div class='t'>{t['placeholder_title']}</div>"
                f"<div class='s'>{t['placeholder_text']}</div></div>", unsafe_allow_html=True)
            st.markdown(f"<div class='disc'>{t['disclaimer']}</div>", unsafe_allow_html=True)
            return
        res, pname, page = saved["res"], saved["name"], saved["age"]
        st.markdown(hero(res) + patient_chips(pname, page), unsafe_allow_html=True)
        if res["status"] != "rejected":
            st.markdown(f"<div class='cardx'><h4>{esc(t['probs_title'])}</h4>{prob_bars(res['probs'])}</div>",
                        unsafe_allow_html=True)
        if res["status"] == "fracture":
            for title, body in info_cards(res["top"], page):
                st.markdown(card(title, body), unsafe_allow_html=True)
            st.markdown(card(t["first_aid_title"], ul(t["first_aid"])), unsafe_allow_html=True)
        elif res["status"] == "no_fracture":
            st.markdown(f"<div class='note'>{esc(INFO['normal'][lang]['note'])}</div>", unsafe_allow_html=True)
        elif res["status"] in ("fracture_unclear", "unclear", "other_fracture"):
            st.markdown(card(t["first_aid_title"], ul(t["first_aid"])) if res["status"] != "unclear" else "",
                        unsafe_allow_html=True)
        if res["status"] in ("fracture", "other_fracture", "fracture_unclear", "no_fracture", "unclear"):
            st.markdown(card(t["prevent_general_title"], ul(t["prevent_general"])), unsafe_allow_html=True)
            st.markdown(f"<div class='note'>{esc(t['see_doctor'])}</div>", unsafe_allow_html=True)
        if res["status"] != "rejected":
            st.download_button(t["download_report"], data=build_report(res, pname, page, saved["b64"]),
                               file_name=f"osteolens_report_{date.today().isoformat()}.html", mime="text/html")
            st.caption(t["report_note"])
        st.markdown(f"<div class='disc'>{esc(t['disclaimer'])}</div>", unsafe_allow_html=True)


# ---------------- مكتبة الكسور ----------------
def library_tab():
    st.markdown(f"<div class='sec-title'>{t['lib_title']}</div>", unsafe_allow_html=True)
    trained = set(get_class_names())
    key = st.selectbox(t["lib_pick"], KEYS, format_func=name_of, key="lib_key")
    on = key in trained
    st.markdown(f"<span class='badge {'on' if on else 'off'}'>{esc(t['lib_trained'] if on else t['lib_info_only'])}</span>",
                unsafe_allow_html=True)
    st.write("")
    cols = st.columns(2, gap="large")
    for i, (title, body) in enumerate(info_cards(key)):
        with cols[i % 2]:
            st.markdown(card(title, body), unsafe_allow_html=True)
    st.markdown(card(t["prevent_general_title"], ul(t["prevent_general"])), unsafe_allow_html=True)
    st.markdown(f"<div class='disc'>{esc(t['disclaimer'])}</div>", unsafe_allow_html=True)


# ---------------- عن المشروع ----------------
def about_tab():
    st.markdown(f"<div class='sec-title'>{t['about_title']}</div>", unsafe_allow_html=True)
    st.write(t["about_intro"])
    st.subheader(t["about_how_title"])
    st.markdown("\n".join(f"{i}. {s}" for i, s in enumerate(t["about_how"], 1)))
    st.subheader(t["about_data_title"])
    st.write(t["about_data"])
    st.subheader(t["about_model_title"])
    st.write(t["about_model"])

    info = load_model_info()
    if info.get("test_accuracy") is not None:
        st.subheader(t["about_metrics_title"])
        items = [(t["m_acc"], info.get("test_accuracy")), (t["m_sens"], info.get("fracture_sensitivity")),
                 (t["m_spec"], info.get("normal_specificity"))]
        cols = st.columns(len(items) + 1)
        for col, (label, val) in zip(cols, items):
            if val is not None:
                col.markdown(f"<div class='metric'><div class='v'>{val*100:.1f}%</div><div class='l'>{esc(label)}</div></div>",
                             unsafe_allow_html=True)
        if info.get("n_test"):
            cols[-1].markdown(f"<div class='metric'><div class='v'>{info['n_test']}</div><div class='l'>{esc(t['m_n'])}</div></div>",
                              unsafe_allow_html=True)
        st.caption(t["m_note"])

    st.subheader(t["about_limits_title"])
    st.markdown("\n".join(f"- {s}" for s in t["about_limits"]))
    st.markdown(f"<div class='disc'>{esc(t['disclaimer'])}</div>", unsafe_allow_html=True)


tab1, tab2, tab3 = st.tabs([t["tab_analyze"], t["tab_library"], t["tab_about"]])
with tab1:
    analyze_tab()
with tab2:
    library_tab()
with tab3:
    about_tab()
