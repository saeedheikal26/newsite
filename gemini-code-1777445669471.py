import streamlit as st
import google.generativeai as genai
import os

# إعداد واجهة الموقع
st.set_page_config(page_title="مساعدي الذكي", layout="centered")
st.title("🤖 تطبيق الذكاء الاصطناعي الخاص بي")
st.write("أهلاً بك! اسأل أي سؤال وسأقوم بالرد عليك باستخدام Gemini.")

# جلب مفتاح الـ API من إعدادات الموقع السرية (Secrets)
api_key = st.secrets["GEMINI_API_KEY"]

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')

    # مكان إدخال السؤال
    user_input = st.text_input("اكتب سؤالك هنا:", "")

    if st.button("إرسال"):
        if user_input:
            with st.spinner('جاري التفكير...'):
                response = model.generate_content(user_input)
                st.success("الرد:")
                st.write(response.text)
        else:
            st.warning("من فضلك اكتب سؤالاً أولاً.")
else:
    st.error("لم يتم العثور على مفتاح API. تأكد من إضافته في الإعدادات.")