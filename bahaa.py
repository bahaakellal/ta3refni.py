import random

# 20 سؤال مع 4 اختيارات لكل سؤال
questions = [
    {"question": "شنو اللون المفضل عندي؟", "options": ["أزرق", "أصفر", "أحمر", "أسود"], "answer": "أصفر"},
    {"question": "شنو الرياضة اللي كندير غالباً؟", "options": ["football", "Handball", "swiming", "gym"], "answer": "Handball"},
    {"question": "شنو المكلة اللي كنفضلها؟", "options": ["pitza", "rachta", "Tacos", "3osban"], "answer": "Tacos"},
    {"question": "شنو المدينة اللي بغيت نزورها؟", "options": ["paris", "danemark", "usa", "Sweden"], "answer": "Sweden"},
    {"question": "شنو المشروب اللي كنشرب أكثر؟", "options": ["9ahwa", "gazouz", "atay", "Jus"], "answer": "Jus"},
    {"question": "شنو اللعبة المفضلة عندي؟", "options": ["FIFA", "PUBG", "Call of Duty", "Minecraft"], "answer": "Minecraft"},
    {"question": "شنو الفصل اللي نفضل؟", "options": ["sayf", "rbi3", "Chta", "khrif"], "answer": "Chta"},
    {"question": "شنو الأكلة اللي ما نحبش؟", "options": ["laft", "hout", "bitraf", "Kabda"], "answer": "Kabda"},
    {"question": "شنو نوع السيارة اللي نحب؟", "options": ["symbole", "fiat", "Mercedes", "bmw"], "answer": "Mercedes"},
    {"question": "شحال الطول ديالي؟", "options": ["1.78", "1.79", "1.80", "1.81"], "answer": "1.80"},
    {"question": "شنو الحاجة اللي كنكره؟", "options": ["مشاهدة التلفاز", "نمشي", "طبخ", "تنظيف"], "answer": "نمشي"},
    {"question": "شنو اللون اللي لبسو غالباً؟", "options": ["أسود", "أزرق", "أبيض", "أحمر"], "answer": "أسود"},
    {"question": "شنو نوع الهاتف اللي عندي؟", "options": ["a33", "m33", "a32", "m32"], "answer": "m32"},
    {"question": "شنو اللغة اللي نفهمها mlih؟", "options": ["العربية", "الفرنسية", "الإنجليزية", "الإسبانية"], "answer": "العربية"},
    {"question": "شنو الوقت اللي كنحس فيه بالنشاط أكثر؟", "options": ["sbah", "hchiya", "lil", "منتصف النهار"], "answer": "lil"},
    {"question": "شنو النشاط المفضل في عطلة نهاية الأسبوع؟", "options": ["السفر", "مشاهدة الأفلام", "الخروج مع الأصدقاء", "اللعب على الكمبيوتر"], "answer": "الخروج مع الأصدقاء"},
    {"question": "شنو المشروب اللي ما كنحبش؟", "options": ["قهوة", "شاي", "عصير برتقال", "مشروبات غازية"], "answer": "مشروبات غازية"},
]

score = 0
print("💥 مرحبا بك فاللعبة ديال chbab! 💥")
name = input("شنو سميتك؟ ").strip()

# ترتيب الأسئلة عشوائي
random.shuffle(questions)

for i, q in enumerate(questions, 1):
    print(f"\nسؤال {i}: {q['question']}")
    # ترتيب الاختيارات عشوائي
    options = q["options"].copy()
    random.shuffle(options)
    
    for idx, opt in enumerate(options, 1):
        print(f"{idx}. {opt}")
    
    while True:
        try:
            ans = int(input("اختار رقم الجواب: "))
            if ans in [1,2,3,4]:
                break
            else:
                print("دخل رقم من 1 حتى 4!")
        except:
            print("دخل رقم صالح!")

    if options[ans-1] == q["answer"]:
        print("✅ saha chikh")
        score += 1
    else:
        print("😢 khsara 3lik")

# حساب النسبة
percentage = (score / len(questions)) * 100
print(f"\n💯 نتيجتك: {score}/{len(questions)} → {percentage:.1f}%")

# الرسائل حسب النسبة
if percentage > 90:
    print("💋 bousa! kent haseb matawsalch di nisba")
elif percentage > 50:
    print("haaaaaaa")
else:
    print("matzidch tahder m3aya")
