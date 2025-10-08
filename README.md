1. URL Prefiksi Tələbi
Bütün API resurslarına giriş mütləq /api/ prefiksi ilə başlamalıdır.

Düzgün Format: http://127.0.0.1:8000/api/blogs/

Səhv Format: http://127.0.0.1:8000/blogs/ (Bu, HTML veb səhifəsinə yönəldilə bilər.)

2. Authentication (Giriş)
Dəyişiklik tələb edən sorğular üçün (POST, PUT, DELETE) öncə token almalısınız.

Token Almaq: POST sorğusunu /api/token/ ünvanına username və password ilə göndərin.

3. Təsdiqlənmiş Sorğular
Token aldıqdan sonra, onu hər bir təhlükəsiz sorğunun Header hissəsində göndərməlisiniz.

4.Post ve ya Put etdikde, mutleq image de yukleyin
