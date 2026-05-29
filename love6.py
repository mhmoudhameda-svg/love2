import streamlit as st

# إعدادات الصفحة الموصى بها لتناسب التصميم
st.set_page_config(
    page_title="مفاجأة خاصة! 🎀",
    page_icon="🎀",
    layout="centered"
)

# 1. ----------------- الخلفية والرسالة -----------------
# تم تعديل الرابط ليكون الرابط المباشر للصورة لتعمل كخلفية بشكل صحيح
BACKGROUND_IMAGE = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRMfn0ZvWm4DsFxe-2XXb6E0r5zFqx07bZSow&sّ"

YOUR_LONG_MESSAGE = """
امون عيوني انتي بنوتهه كتكوته عارف انك زعلانه الدنيا مزعليتك الكل مزعلك 
لو الكل عليكي يعيوني انا معك حبيت اشكرك على اشياء كثير كشرا لانك معي
وجنبي وبتحسي بحالتي وبتشاركيني يومك وبتحبيني لما ما بحب حالي مهما
حاولت اوصفلك قديش بحبك مش هعرف اعطيكي حقك انتي الله رزقني فيكي وانتي 
اجمل اختياراتي وانتي نعمتي وروحي وكفايتي الي بعدك ما رح احتاج شي وانتي 
روحي الي ما بقدر اعيش من دونها نيالي فيكي وبحنيتك وبعيونك انتي يعيوني 
بتسوي الكون بلي فيه ضحكتك بتسوى كل اشي ما في زيك مهما حاولت ادور مش 
هلاقي زيك انتي راحتي وسعادتي انا هون عشانك هضل جنبك ومش هسيبك شو مصار 
بحبك بطريقه محدش بعرفها غيري وجودك جنبي بخيليني اسعد واحد بدنيا 
بحبك بكل حالاتك بفرحك وبحزنك وبنكدك فرحتك بشوفها بعيوني اسعد شي وجودك 
خلاني احسن وافرح شخص بدنيا حتى لو حكينا ثانيه انتي الشي الوحيد الي ما ندمت 
على حبو انتي حنونه وقلبك طيب واحسن انسانه بحياتي بحبك يعيوني مهما حكيت مش 
هقدر اوصفلك كميه الي حب  الي بحبك اياها حزن معك ولا الف ضحكه نع غيرك ما بدي 
غير اني اكمل باقي عمري معك  موااهههه بحبك يعيوني بعرف الرساله طويله بس مش 
حبي الك اكبر بكثير وتستاهلي اكثر من هيك 🎀💋💕🌹
"""
# --------------------------------------------------------

# كود الـ HTML والـ CSS والـ JS
html_content = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 95vh;
            
            background-image: url('[BG_URL_PLACEHOLDER]');
            background-color: #fff0f5; 
            background-size: 280px auto; 
            background-repeat: repeat;
            
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            overflow-y: auto;
            padding: 20px 0;
        }

        .container-cell {
            text-align: center;
            position: relative;
            background: rgba(255, 255, 255, 0.96);
            padding: 35px;
            border-radius: 30px;
            box-shadow: 0 15px 35px rgba(255, 105, 180, 0.35);
            border: 4px solid #ffb6c1;
            backdrop-filter: blur(8px);
            max-width: 450px;
            width: 85%;
            margin: auto;
            max-height: 220px;
            overflow: hidden;
            transition: max-height 1.2s cubic-bezier(0.1, 0.8, 0.3, 1), opacity 0.5s ease;
        }

        .container-cell.open {
            max-height: 2000px; /* زيادة المساحة لتستوعب النص الطويل */
        }

        .heart-wrapper {
            position: relative;
            width: 150px;
            height: 150px;
            margin: 0 auto;
            cursor: pointer;
            z-index: 10;
        }

        svg {
            width: 100%;
            height: 100%;
        }

        .heart-shape {
            fill: none;
            stroke: #ff4d79;
            stroke-width: 2.5;
            transform-origin: center;
        }

        .line-1 { animation: pulseWave 2s cubic-bezier(0.1, 0.8, 0.3, 1) infinite; }
        .line-2 {
            animation: pulseWave 2s cubic-bezier(0.1, 0.8, 0.3, 1) infinite;
            animation-delay: 0.6s;
            stroke: #ff6699;
            stroke-width: 1.5;
        }
        .line-3 {
            animation: pulseWave 2s cubic-bezier(0.1, 0.8, 0.3, 1) infinite;
            animation-delay: 1.2s;
            stroke: #ff1a53;
            stroke-width: 1;
        }

        @keyframes pulseWave {
            0% { transform: scale(0.05); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 0.8; }
            100% { transform: scale(1); opacity: 0; }
        }

        .heart-wrapper.clicked .heart-shape {
            animation: none;
            fill: #ff3366;
            stroke: #ff3366;
            transform: scale(0.95);
            transition: all 0.5s ease;
        }
        
        .heart-wrapper.clicked {
            animation: finalPulse 0.6s infinite alternate ease-in-out;
        }

        @keyframes finalPulse {
            to { transform: scale(1.05); }
        }

        .message-content {
            margin-top: 25px;
            opacity: 0;
            transform: translateY(20px);
            transition: opacity 0.8s 0.2s ease, transform 0.8s 0.2s ease;
        }

        .container-cell.open .message-content {
            opacity: 1;
            transform: translateY(0);
        }

        .message-text {
            font-size: 18px;
            line-height: 1.7;
            font-weight: bold;
            color: #c2185b;
            text-align: justify;
            white-space: pre-line;
            border-top: 2px dashed #ffb6c1;
            padding-top: 20px;
        }

        .hint {
            color: #ff6699;
            font-size: 14px;
            font-weight: 500;
            margin-top: 10px;
            transition: opacity 0.3s;
        }
    </style>
</head>
<body>

    <div class="container-cell" id="mainCell">
        <div class="heart-wrapper" id="heartBtn" onclick="revealLongMessage()">
            <svg viewBox="0 0 32 32">
                <path class="heart-shape line-1" d="M16,28.221 L3.562,15.783 C0.146,12.367 0.146,6.824 3.562,3.408 C6.978,-0.008 12.521,-0.008 15.937,3.408 L16,3.471 L16.063,3.408 C19.479,-0.008 25.022,-0.008 28.438,3.408 C31.854,6.824 31.854,12.367 28.438,15.783 L16,28.221 Z" />
                <path class="heart-shape line-2" d="M16,28.221 L3.562,15.783 C0.146,12.367 0.146,6.824 3.562,3.408 C6.978,-0.008 12.521,-0.008 15.937,3.408 L16,3.471 L16.063,3.408 C19.479,-0.008 25.022,-0.008 28.438,3.408 C31.854,6.824 31.854,12.367 28.438,15.783 L16,28.221 Z" />
                <path class="heart-shape line-3" d="M16,28.221 L3.562,15.783 C0.146,12.367 0.146,6.824 3.562,3.408 C6.978,-0.008 12.521,-0.008 15.937,3.408 L16,3.471 L16.063,3.408 C19.479,-0.008 25.022,-0.008 28.438,3.408 C31.854,6.824 31.854,12.367 28.438,15.783 L16,28.221 Z" />
            </svg>
        </div>
        
        <div class="hint" id="hintText">..  اضغطي على القلب! 🎀</div>
        
        <div class="message-content" id="msgContent">
            <div class="message-text">[TARGET_MESSAGE]</div>
        </div>
    </div>

    <script>
        function revealLongMessage() {
            document.getElementById('heartBtn').classList.add('clicked');
            document.getElementById('mainCell').classList.add('open');
            document.getElementById('hintText').style.opacity = '0';
        }
    </script>
</body>
</html>
"""

# دمج البيانات
html_content = html_content.replace("[BG_URL_PLACEHOLDER]", BACKGROUND_IMAGE)
html_content = html_content.replace("[TARGET_MESSAGE]", YOUR_LONG_MESSAGE)

# عرض الصفحة داخل Streamlit باستخدام دالة المكونات (مع تحديد ارتفاع مناسب لرؤية الرسالة كاملة)
st.components.v1.html(html_content, height=850, scrolling=True)