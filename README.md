# Directory Structure Generator

Bu Python skripti direktoriya tuzilmasini chiroyli daraxt ko'rinishida (`├──`, `└──` belgilari bilan) chiqaradi, natijani faylga (standart: `structure.txt`) yozadi va konsolda rangli ko'rinishda ko'rsatadi. Loyiha papkalarini hujjatlashtirish, README fayllari uchun tuzilma yaratish yoki tuzilmani vizual ko'rish uchun ideal.

## Xususiyatlari
- **Rekursiv skanerlash**: Direktoriya va uning ichidagi barcha papka/fayllarni ko'rib chiqadi.
- **Rangli konsol chiqishi**: Papkalar ko'k, Python fayllari yashil, konfiguratsiya/log fayllari sariq, boshqa fayllar oq rangda ko'rsatiladi (`colorama` yordamida).
- **Moslashuvchan filtrlar**:
  - Yashirin fayllar/papkalar (`.git`, `__pycache__`) va maxsus papkalar (`venv`, `migrations`) ni e'tiborsiz qoldirish.
  - Fayl kengaytmalarini filtrlaydi (masalan, `.css`, `.js`, `.png`), foydalanuvchi o'zi ro'yxat belgilaydi.
- **Chiroyli chiqish**: To'g'ri indentatsiya (`│`, `├──`, `└──`) bilan daraxt ko'rinishi.
- **Faylga yozish**: Rangsiz natija `structure.txt` fayliga saqlanadi.

## Namuna Chiqish
Agar sizning `practice_platform` direktoriyangiz quyidagicha bo'lsa:
```text
practice_platform/
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── prod.py
│   │   └── app.conf
├── core/
│   ├── entities/
│   │   ├── student.py
│   │   └── user.py
└── tests/
└── unit/
```

**Konsol chiqishi** (rangli):
```text
practice_platform/ (ko'k rangda)
│
├── config/ (ko'k rangda)
│   ├── settings/ (ko'k rangda)
│   │   ├── base.py (yashil rangda)
│   │   ├── prod.py (yashil rangda)
│   │   └── app.conf (sariq rangda)
├── core/ (ko'k rangda)
│   ├── entities/ (ko'k rangda)
│   │   ├── student.py (yashil rangda)
│   │   └── user.py (yashil rangda)
└── tests/ (ko'k rangda)
└── unit/ (ko'k rangda)
```

**Fayl chiqishi** (`structure.txt`, rangsiz):
```
practice_platform/
│
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── prod.py
│   │   └── app.conf
├── core/
│   ├── entities/
│   │   ├── student.py
│   │   └── user.py
└── tests/
└── unit/
```

## O'rnatish
1. **Python talablari**: Python 3.6 yoki undan yuqori.
2. **Colorama o'rnatish**: Rangli chiqish uchun `colorama` kutubxonasi kerak.
    ```bash
   pip install colorama
    ```

3. Repozitoriyani klonlang:
    ```bash
    git clone https://github.com/swe-samandar/directory-structure-generator.git
    cd directory-structure-generator
    ```

## Ishlatish
1. Skriptni (structure.py) loyiha direktoriyangizda saqlang.

2. Direktoriya yo'lini sozlang (__BASE_DIR o'zgaruvchisi, masalan, Path(__file__).parent__).
Skriptni ishga tushiring:

3. Skriptni ishga tushiring:
    ```bash
    python structure.py
4. Natija:
    - Konsolda rangli daraxt tuzilmasi ko'rsatiladi (papkalar ko'k, .py yashil, .conf/.log sariq boshqalar oq).
    - structure.txt fayliga rangsiz tuzilma yoziladi.


## Misol 1: Standart sozlamalar bilan
```python
from pathlib import Path
from structure import Structure

BASE_DIR = Path(__file__).parent / 'my_project'
structure = Structure(base_dir=BASE_DIR)
structure.run()
```

### Natija:

Konsolda:
- Rangli daraxt tuzilmasi (masalan, my_project/ ko'k, script.py yashil).
- Faylda: my_project/structure.txt da rangsiz tuzilma.



## Misol 2: Maxsus filtrlar bilan
```python
structure = Structure(
    base_dir=Path('my_project'),
    file_name='custom_structure.txt',
    hide_extensions=['.txt', '.pdf'],
    hide_folders=['logs', 'temp']
)
structure.run()
```

### Natija:

- .txt, .pdf fayllari va logs, temp papkalari chiqishda ko'rinmaydi.
- Konsolda rangli, custom_structure.txt da rangsiz chiqish.


## Moslashtirish

- ### Fayl nomini o'zgartirish:
```python
structure = Structure(file_name='my_structure.txt')
```

- ### Yashirin fayllarni ko'rsatish:
```python
structure = Structure(hide_hidden=False)
```

- ### Maxsus papkalarni filtrlash:
```python
structure = Structure(hide_folders=['logs', 'cache'])
```

- ### Maxsus fayl kengaytmalarini filtrlash:
```python
structure = Structure(hide_extensions=['.txt', '.pdf', '.docx'])
```

- ### Ranglarni o'zgartirish: `_get_colored_name` metodida ranglarni moslashtiring:
```python
def _get_colored_name(self, item):
    if item.is_dir():
        return f"{Fore.BLUE}{item.name}{Style.RESET_ALL}"  # Papkalar ko'k
    elif item.name.endswith('.txt'):
        return f"{Fore.YELLOW}{item.name}{Style.RESET_ALL}"  # Matn fayllari sariq
    # ...
```


## Kod Tuzilish

### Skript Structure sinfidan iborat bo'lib, quyidagi metodlarni o'z ichiga oladi:

- `__init__`: Sinfni sozlaydi, direktoriya, fayl nomi, filtrlar va rangli chiqish ro'yxatini belgilaydi.

- `_should_ignore`: Yashirin fayllar, papkalar va kengaytmalarni filtrlash qoidalarini tekshiradi.

- `_get_colored_name`: Fayl yoki papka nomini rang bilan qaytaradi (papkalar ko'k, .py yashil, .conf/.log sariq, boshqalar oq).

- `_scan_directory`: Direktoriyani rekursiv skanerlab, daraxt tuzilmasini ikki ro'yxatda (rangli va rangsiz) yaratadi.

- `write_structure`: Natijani faylga yozadi va konsolda rangli chiqish ko'rsatadi.

- `run`: Umumiy jarayonni boshqaradi.


## Muammolarni Hal Qilish

- `Direktoriya topilmadi`: BASE_DIR yo'lining to'g'ri ekanligini tekshiring.

- `Faylga yozish xatosi`: Fayl yo'li va ruxsatlarni tekshiring.

- `Ranglar ko'rinmaydi`: Terminalingiz ranglarni qo'llab-quvvatlashini va colorama o'rnatilganligini tekshiring (pip install colorama).

- `Chiqish noto'g'ri`: hide_hidden, hide_folders, yoki hide_extensions sozlamalarini qayta ko'rib chiqing.


## Hissalar

### Hissalar xush kelibsiz! Yangi funksiya qo'shmoqchi bo'lsangiz:
1. Repozitoriyani fork qiling.

2. Yangi branch yarating (`git checkout -b feature/new-feature`).

3. O'zgarishlarni commit qiling (`git commit -m "Yangi funksiya qo'shildi"`).

4. Pull request yuboring.



## Aloqa
### Savollar yoki takliflar uchun: samandarnemataliyev@gmail.com yoki GitHub Issues orqali murojaat qiling.