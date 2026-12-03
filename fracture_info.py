"""معلومات تعليمية مبسطة عن أنواع الكسور (عربي/إنجليزي).
ملحوظة: الأرقام (مدة الالتئام) تقديرات عامة للتعليم فقط، وتختلف حسب العظمة ومكانها وشدة الكسر وحالة المريض.
"""
from config import CHILD_MAX_AGE, SENIOR_MIN_AGE

# مفاتيح الأنواع (نفس الأسماء اللي بيطلعها النوتبوك في class_names.json)
KEYS = ["avulsion", "comminuted", "dislocation", "greenstick", "hairline",
        "impacted", "longitudinal", "oblique", "pathological", "spiral"]


def age_group(age: int) -> str:
    if age <= CHILD_MAX_AGE:
        return "child"
    if age >= SENIOR_MIN_AGE:
        return "senior"
    return "adult"


def heal_range(key: str, group: str):
    return INFO.get(key, {}).get("heal", {}).get(group)


INFO = {
    "comminuted": {
        "heal": {"child": (6, 12), "adult": (12, 24), "senior": (16, 30)},
        "ar": {
            "name": "كسر مفتت (Comminuted)",
            "what": "العظمة بتتكسر لـ 3 قطع أو أكتر. بيحصل غالبًا مع إصابة قوية، وده بيخليه أصعب في العلاج من الكسر البسيط.",
            "common": "أكتر في البالغين لأن الإصابات القوية (حوادث، سقوط من ارتفاع) أكتر عندهم. وبيحصل كمان مع كبار السن لما العظم يكون ضعيف.",
            "causes": ["حوادث الطرق", "سقوط من ارتفاع", "إصابات رياضية عنيفة أو سحق", "هشاشة العظام عند كبار السن"],
            "prevention": ["ربط حزام الأمان وارتداء الخوذة", "استخدام معدات الحماية في الشغل والأماكن العالية", "علاج هشاشة العظام والمتابعة مع الطبيب"],
            "treatment": "غالبًا بيحتاج جراحة لتثبيت القطع (شرائح ومسامير أو مسمار نخاعي)، وممكن جبس أو جبيرة بعد كده.",
        },
        "en": {
            "name": "Comminuted fracture",
            "what": "The bone breaks into three or more pieces. It usually follows a strong injury and is harder to treat than a simple fracture.",
            "common": "More common in adults because high-energy injuries (accidents, falls from height) are more frequent. Also seen in older people when bones are weak.",
            "causes": ["Road traffic accidents", "Falls from a height", "Violent sports injuries or crush injuries", "Osteoporosis in older adults"],
            "prevention": ["Wear seat belts and helmets", "Use protective equipment at work and at heights", "Treat osteoporosis and follow up with a doctor"],
            "treatment": "Often needs surgery to fix the pieces (plates and screws or a rod), sometimes followed by a cast or splint.",
        },
    },
    "greenstick": {
        "heal": {"child": (3, 6), "adult": (6, 10), "senior": (8, 14)},
        "ar": {
            "name": "كسر الغصن الأخضر (Greenstick)",
            "what": "كسر ناقص: العظمة بتنثني وتتشقق من ناحية واحدة من غير ما تنقسم بالكامل، زي الغصن الأخضر لما بتحاول تكسره.",
            "common": "بيحصل تقريبًا في الأطفال بس (غالبًا تحت 10 سنين) لأن عظمهم لسه لين ومرن. نادر جدًا في البالغين.",
            "causes": ["وقعة على اليد وهي مفرودة", "اللعب والجري والتسلق", "إصابات الرياضة", "ضربة مباشرة على الذراع أو الساق"],
            "prevention": ["متابعة الأطفال أثناء اللعب واستخدام واقيات الرياضة", "تأمين البيت والملاعب (سلالم، أسطح زلقة)", "غذاء فيه كالسيوم وفيتامين د ونشاط بدني منتظم"],
            "treatment": "غالبًا جبس أو جبيرة، وأحيانًا الطبيب بيعدّل وضع العظمة الأول.",
        },
        "en": {
            "name": "Greenstick fracture",
            "what": "An incomplete fracture: the bone bends and cracks on one side without breaking all the way through, like a young green twig.",
            "common": "Almost only seen in children (usually under 10) because their bones are still soft and flexible. Very rare in adults.",
            "causes": ["Falling on an outstretched hand", "Play, running and climbing", "Sports injuries", "A direct blow to the arm or leg"],
            "prevention": ["Supervise children while playing and use sports protection", "Make the home and playgrounds safe (stairs, slippery floors)", "A diet with calcium and vitamin D and regular physical activity"],
            "treatment": "Usually a cast or splint; sometimes the doctor first realigns the bone.",
        },
    },
    "spiral": {
        "heal": {"child": (4, 6), "adult": (8, 12), "senior": (12, 20)},
        "ar": {
            "name": "كسر حلزوني (Spiral)",
            "what": "خط الكسر بيلف حوالين العظمة زي الحلزون، وبيحصل لما العظمة تتعرض لقوة لف.",
            "common": "بيحصل في الأطفال والبالغين. عند الأطفال الصغار جدًا الطبيب بيراجع سبب الإصابة كإجراء روتيني.",
            "causes": ["لف الرجل أو الذراع بقوة وهي ثابتة", "إصابات رياضية (كورة، تزلج)", "وقعة مع التواء", "حوادث"],
            "prevention": ["الإحماء قبل الرياضة واستخدام حذاء مناسب", "تجنب الأسطح الزلقة", "تقوية العضلات لتثبيت المفاصل"],
            "treatment": "جبس لو العظمة في مكانها، وجراحة تثبيت لو فيه إزاحة.",
        },
        "en": {
            "name": "Spiral fracture",
            "what": "The fracture line winds around the bone like a spiral. It happens when the bone is exposed to a twisting force.",
            "common": "Seen in both children and adults. In very young children the doctor routinely reviews how the injury happened.",
            "causes": ["Forceful twisting of a leg or arm while it is fixed", "Sports injuries (football, skiing)", "A fall with a twist", "Accidents"],
            "prevention": ["Warm up before sport and wear suitable shoes", "Avoid slippery surfaces", "Strengthen muscles that stabilise the joints"],
            "treatment": "A cast if the bone is in place, or fixation surgery if it has shifted.",
        },
    },
    "oblique": {
        "heal": {"child": (4, 8), "adult": (8, 14), "senior": (12, 20)},
        "ar": {
            "name": "كسر مائل (Oblique)",
            "what": "خط الكسر بيمشي بزاوية مائلة على العظمة.",
            "common": "بيحصل في كل الأعمار، وشائع بعد الوقعات والإصابات الرياضية.",
            "causes": ["ضربة بزاوية", "وقعة على العظمة", "إصابات رياضية", "حوادث"],
            "prevention": ["معدات الحماية أثناء الرياضة", "الانتباه على الأسطح الزلقة والسلالم", "تقوية العظام بالغذاء والرياضة"],
            "treatment": "جبس لو العظمة ثابتة، أو جراحة تثبيت لو فيه إزاحة لأن الكسر المائل ممكن ينزلق.",
        },
        "en": {
            "name": "Oblique fracture",
            "what": "The fracture line runs at a slanted angle across the bone.",
            "common": "Seen at all ages; common after falls and sports injuries.",
            "causes": ["A blow at an angle", "A fall onto the bone", "Sports injuries", "Accidents"],
            "prevention": ["Protective gear during sport", "Take care on slippery floors and stairs", "Strengthen bones with diet and exercise"],
            "treatment": "A cast if the bone is stable, or fixation surgery if displaced, because oblique fractures can slip.",
        },
    },
    "hairline": {
        "heal": {"child": (4, 8), "adult": (6, 10), "senior": (8, 14)},
        "ar": {
            "name": "كسر شعري / إجهادي (Hairline)",
            "what": "شرخ رفيع جدًا في العظمة، وممكن ما يظهرش بوضوح في الأشعة العادية في الأول.",
            "common": "شائع في الرياضيين والعدّائين والبالغين النشيطين، وكمان مع ضعف العظام.",
            "causes": ["إجهاد متكرر (جري، قفز)", "زيادة التدريب فجأة", "ضعف العظام", "حذاء غير مناسب"],
            "prevention": ["زيادة التدريب بالتدريج", "حذاء مناسب وراحة كافية", "كالسيوم وفيتامين د"],
            "treatment": "راحة وتجنب الحمل على العظمة، وممكن جبيرة أو عكازات. نادرًا بيحتاج جراحة.",
        },
        "en": {
            "name": "Hairline (stress) fracture",
            "what": "A very thin crack in the bone that may not be clearly visible on a plain X-ray at first.",
            "common": "Common in athletes, runners and active adults, and also with weak bones.",
            "causes": ["Repetitive stress (running, jumping)", "A sudden increase in training", "Weak bones", "Unsuitable footwear"],
            "prevention": ["Increase training gradually", "Suitable shoes and enough rest", "Calcium and vitamin D"],
            "treatment": "Rest and avoiding load on the bone; sometimes a splint or crutches. Surgery is rarely needed.",
        },
    },
    "impacted": {
        "heal": {"child": (4, 6), "adult": (6, 10), "senior": (8, 16)},
        "ar": {
            "name": "كسر مندمج (Impacted)",
            "what": "طرفا العظمة المكسورة بيتدخلوا في بعض بقوة.",
            "common": "شائع في كبار السن (الرسغ، الكتف، الحوض) وبعد السقوط من ارتفاع في البالغين.",
            "causes": ["سقوط على اليد أو الكتف", "سقوط من ارتفاع", "قوة ضغط على العظمة", "هشاشة العظام"],
            "prevention": ["تأمين البيت ضد السقوط (إضاءة، سجاجيد مثبتة)", "علاج هشاشة العظام", "تمارين التوازن لكبار السن"],
            "treatment": "أحيانًا جبس بس لأن العظمة بتبقى مثبتة بنفسها، وأحيانًا جراحة حسب المكان والزاوية.",
        },
        "en": {
            "name": "Impacted fracture",
            "what": "The broken ends of the bone are driven forcefully into each other.",
            "common": "Common in older adults (wrist, shoulder, hip) and after falls from a height in adults.",
            "causes": ["Falling on the hand or shoulder", "Falls from a height", "Compressive force on the bone", "Osteoporosis"],
            "prevention": ["Make the home fall-safe (lighting, fixed rugs)", "Treat osteoporosis", "Balance exercises for older adults"],
            "treatment": "Sometimes only a cast because the bone holds itself in place; sometimes surgery depending on location and angle.",
        },
    },
    "avulsion": {
        "heal": {"child": (3, 6), "adult": (4, 8), "senior": (6, 12)},
        "ar": {
            "name": "كسر نزع (Avulsion)",
            "what": "وتر أو رباط بيشد قطعة صغيرة من العظمة بعيد عنها.",
            "common": "شائع في المراهقين والرياضيين لأن مناطق النمو في عظمهم لسه أضعف من الأوتار.",
            "causes": ["حركة مفاجئة قوية (جري سريع، شوت كورة)", "قفز وهبوط", "إصابات رياضية", "التواء شديد"],
            "prevention": ["إحماء وإطالة قبل الرياضة", "تقوية العضلات تدريجيًا", "عدم الإجهاد الزايد للأطفال والمراهقين الرياضيين"],
            "treatment": "راحة وجبيرة غالبًا، وجراحة لو القطعة اتحركت بعيد عن مكانها.",
        },
        "en": {
            "name": "Avulsion fracture",
            "what": "A tendon or ligament pulls a small piece of bone away from the main bone.",
            "common": "Common in teenagers and athletes because the growth areas of their bones are weaker than the tendons.",
            "causes": ["A sudden forceful movement (sprinting, kicking)", "Jumping and landing", "Sports injuries", "Severe sprains"],
            "prevention": ["Warm up and stretch before sport", "Strengthen muscles gradually", "Avoid overtraining in young athletes"],
            "treatment": "Usually rest and a splint; surgery if the fragment has moved far from its place.",
        },
    },
    "longitudinal": {
        "heal": {"child": (6, 10), "adult": (8, 14), "senior": (12, 20)},
        "ar": {
            "name": "كسر طولي (Longitudinal)",
            "what": "الشرخ بيمشي على طول العظمة. نوع نادر نسبيًا.",
            "common": "بيحصل غالبًا في البالغين مع قوة ضغط على طول العظمة.",
            "causes": ["قوة ضغط على طول العظمة", "سقوط من ارتفاع", "حوادث"],
            "prevention": ["الحذر من السقوط من ارتفاع", "معدات الحماية", "تقوية العظام بالغذاء والرياضة"],
            "treatment": "حسب الحالة: جبس أو جراحة. وأحيانًا الطبيب بيطلب أشعة مقطعية لتأكيد التشخيص.",
        },
        "en": {
            "name": "Longitudinal fracture",
            "what": "The crack runs along the length of the bone. A relatively rare type.",
            "common": "Mostly seen in adults with a compressive force along the bone.",
            "causes": ["Compressive force along the bone", "Falls from a height", "Accidents"],
            "prevention": ["Avoid falls from heights", "Protective equipment", "Strengthen bones with diet and exercise"],
            "treatment": "Depends on the case: a cast or surgery. The doctor may order a CT scan to confirm.",
        },
    },
    "dislocation": {
        "heal": {"child": (6, 12), "adult": (8, 16), "senior": (12, 24)},
        "ar": {
            "name": "كسر مع خلع (Fracture-Dislocation)",
            "what": "كسر في العظمة مع خروج المفصل من مكانه في نفس الوقت. حالة خطيرة بتحتاج تدخل سريع.",
            "common": "بيحصل غالبًا في البالغين بعد إصابات قوية.",
            "causes": ["حوادث", "سقوط من ارتفاع", "إصابات رياضية عنيفة"],
            "prevention": ["حزام الأمان والخوذة", "معدات الحماية في الرياضة والشغل", "الحذر من السقوط"],
            "treatment": "رد الخلع وتثبيت الكسر، وغالبًا بجراحة. ممكن يأثر على الأعصاب والأوعية الدموية فلازم طوارئ فورًا.",
        },
        "en": {
            "name": "Fracture-dislocation",
            "what": "A broken bone together with a joint pushed out of its place. A serious injury that needs urgent care.",
            "common": "Mostly seen in adults after strong injuries.",
            "causes": ["Accidents", "Falls from a height", "Violent sports injuries"],
            "prevention": ["Seat belts and helmets", "Protective gear in sport and work", "Avoid falls"],
            "treatment": "Putting the joint back and fixing the fracture, usually with surgery. It can affect nerves and blood vessels, so go to the emergency room immediately.",
        },
    },
    "pathological": {
        "heal": {"child": (6, 12), "adult": (12, 24), "senior": (16, 36)},
        "ar": {
            "name": "كسر مرضي (Pathological)",
            "what": "كسر بيحصل في عظمة ضعيفة بسبب مرض، حتى مع إصابة بسيطة جدًا أو من غير إصابة.",
            "common": "شائع في كبار السن ومرضى هشاشة العظام أو الأورام أو عدوى العظام.",
            "causes": ["هشاشة العظام", "أورام في العظام", "عدوى في العظام", "أمراض تانية بتضعف العظم"],
            "prevention": ["قياس كثافة العظام بعد سن معين", "كالسيوم وفيتامين د ونشاط بدني", "علاج المرض الأساسي"],
            "treatment": "علاج الكسر نفسه مع علاج السبب الأساسي، والخطة بيحددها فريق طبي.",
        },
        "en": {
            "name": "Pathological fracture",
            "what": "A fracture in a bone weakened by disease, even with a very minor injury or none at all.",
            "common": "Common in older adults and in people with osteoporosis, bone tumours or bone infection.",
            "causes": ["Osteoporosis", "Bone tumours", "Bone infection", "Other diseases that weaken bone"],
            "prevention": ["Bone density screening after a certain age", "Calcium, vitamin D and physical activity", "Treat the underlying disease"],
            "treatment": "Treating the fracture together with the underlying cause; the medical team decides the plan.",
        },
    },
    "other": {
        "ar": {
            "name": "كسر من نوع غير مُدرَّب عليه (Other fracture)",
            "what": "الموديل شاف علامات كسر في الصورة، لكن نوعه مش من الأنواع اللي اتدرب على التعرف عليها.",
        },
        "en": {
            "name": "Fracture of an untrained type (Other fracture)",
            "what": "The model saw signs of a fracture, but its type is not among the types it was trained to recognise.",
        },
    },
    "normal": {
        "ar": {
            "name": "لم يتم التعرف على كسر",
            "what": "الموديل ما قدرش يتعرف على علامات كسر واضحة في الصورة دي. ده مش معناه إن العظمة سليمة.",
            "note": "الموديل مش بيقدر يأكد إن العظم سليم. الكسور الدقيقة (زي الشعرية) ممكن ما تظهرش في الأشعة العادية، فلو فيه ألم أو ورم أو صعوبة في الحركة اعرض نفسك على الطبيب.",
        },
        "en": {
            "name": "No fracture recognised",
            "what": "The model could not recognise clear signs of a fracture in this image. This does not mean the bone is healthy.",
            "note": "The model cannot confirm that a bone is healthy. Subtle fractures (such as hairline ones) may not show on a plain X-ray, so if there is pain, swelling or difficulty moving, see a doctor.",
        },
    },
}
