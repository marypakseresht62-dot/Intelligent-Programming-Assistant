# Educational Agent 🎓

یک دستیار آموزشی هوشمند برای یادگیری برنامه‌نویسی، ساخته شده با LangChain و Streamlit.

---

## قابلیت‌ها

- **Quiz Generator** — تولید کوییز از هر موضوع برنامه‌نویسی
- **Code Generator** — تولید مثال‌های کد آموزشی
- **GitHub Reviewer** — بررسی ریپازیتوری GitHub و ارائه بازخورد
- **Learning Roadmap** — طراحی مسیر یادگیری شخصی‌سازی شده
- **Web Search** — جستجو در اینترنت برای منابع و مستندات به‌روز
- **Student Level Detection** — تشخیص و تنظیم پاسخ‌ها بر اساس سطح دانشجو
- **Conversation Summary** — خلاصه‌سازی مکالمات طولانی

---

## ساختار پروژه

```
educational_agent/
├── agent.py                  ← ساخت agent اصلی
├── chat.py                   ← منطق مکالمه و middleware ها
├── app.py                    ← رابط کاربری Streamlit
│
├── prompts/
│   └── system_prompt.py      ← پرامپت اصلی agent
│
├── tools/
│   ├── quiz.py               ← Quiz Generator Tool
│   ├── code_gen.py           ← Code Generator Tool
│   ├── github_review.py      ← GitHub Review Tool
│   └── roadmap.py            ← Learning Roadmap Tool
│
└── middleware/
    ├── student_level.py      ← تشخیص و مدیریت سطح دانشجو
    ├── context.py            ← ذخیره context دانشجو
    └── summarizer.py         ← خلاصه‌سازی مکالمه
```

---

## نصب و اجرا

**1. ساخت محیط مجازی**
```bash
python -m venv venv
source venv/bin/activate
```

**2. نصب dependency ها**
```bash
pip install -r requirements.txt
```

**3. تنظیم متغیرهای محیطی**

فایل `.env` بسازید:
```
OPENAI_API_KEY=your_api_key
TAVILY_API_KEY=your_tavily_key
GITHUB_TOKEN=your_github_token
```

**4. اجرا**
```bash
streamlit run app.py
```

---

## نمونه سوال‌ها

```
Generate a quiz about React Hooks
Generate a FastAPI CRUD example
Create a roadmap for becoming a Backend Developer
Review this repository: https://github.com/username/repo
Find resources for learning Docker
```

---

## تکنولوژی‌ها

- [LangChain](https://python.langchain.com/) — framework اصلی agent
- [Streamlit](https://streamlit.io/) — رابط کاربری
- [Tavily](https://tavily.com/) — جستجوی اینترنت
- [OpenAI GPT-4o-mini](https://openai.com/) — مدل زبانی
