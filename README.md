# url-shortener

Foydalanuvchi so'rov yuboradi
↓
main.py (qabul qiladi)
↓
routes/url.py (qaysi endpointga?)
↓
schemas.py (ma'lumot to'g'rimi?)
↓
utils.py (qisqa kod yaratadi)
↓
models.py + database.py (bazaga saqlaydi)
↓
Javob qaytariladi


Foydalanuvchi yuboradi:
{"original_url": "https://google.com"}
↓
URLCreate tekshiradi — to'g'ri URL-mi?
↓
Bazaga saqlanadi
↓
URLResponse formatida javob qaytadi:
{
"id": 1,
"original_url": "https://google.com",
"short_code": "abc123",
"created_at": "2024-01-01T10:00:00",
"click_count": 0
}
