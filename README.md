# Skill Swap App 🚀

यह एक Flask-आधारित वेब और मोबाइल एप्लिकेशन बैकएंड है जो उपयोगकर्ताओं को अपने कौशल (Skills) को आपस में बदलने और साझा करने की सुविधा देता है। यह प्रोजेक्ट क्लाउड पर 24x7 लाइव रहने के लिए Render.com और Gunicorn सर्वर के साथ पूरी तरह से ऑप्टिमाइज्ड है।

## 🛠️ मुख्य तकनीकें (Tech Stack)
* **Backend:** Python (Flask)
* **WSGI Server:** Gunicorn (생산/Production के लिए)
* **Deployment:** Render.com
* **Frontend Compatibility:** Web-to-App Converters (Android APK के लिए)

## 🚀 स्थानीय सेटअप (Local Installation)

यदि आप इस प्रोजेक्ट को अपने कंप्यूटर पर स्थानीय रूप से चलाना चाहते हैं, तो इन चरणों का पालन करें:

1. **रिपॉजिटरी को क्लोन करें:**
   ```bash
   git clone https://github.com
   cd skill-swap-app
   ```

2. **वर्चुअल एनवायरनमेंट बनाएं और चालू करें:**
   ```bash
   python -m venv .venv
   # विंडोज के लिए:
   .venv\Scripts\activate
   ```

3. **जरूरी लाइब्रेरी इंस्टॉल करें:**
   ```bash
   pip install -r requirements.txt
   ```

4. **सर्वर चालू करें:**
   ```bash
   python app.py
   ```
   आपका सर्वर स्थानीय स्तर पर `http://127.0.0.1:8080` पर चलने लगेगा।

## 🌐 क्लाउड पर डिप्लॉयमेंट (Render Settings)

इस प्रोजेक्ट को कंप्यूटर शटडाउन करने के बाद भी हमेशा लाइव रखने के लिए Render.com पर निम्नलिखित सेटिंग्स का उपयोग करें:

* **Runtime:** `Python`
* **Build Command:** `pip install -r requirements.txt`
* **Start Command:** `gunicorn app:app`

## 📱 मोबाइल ऐप (APK) कन्वर्शन
Render से मिलने वाले स्थायी `https://...onrender.com` लिंक को किसी भी Web-to-App कनवर्टर (जैसे Webintoapp) में डालकर इसका परमानेंट एंड्रॉइड APK जनरेट किया जा सकता है।
