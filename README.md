# envda

Envda — professional Python loyiha shabloni bo‘lib, `src` tuzilmasi, CLI kirish nuqtasi va ishlab chiquvchi vositalari bilan birga keladi.

## Loyihaning tuzilishi

- `src/envda/` - paket manba kodi
- `tests/` - avtomatlashtirilgan birlik testlari
- `docs/` - arxitektura va ishlab chiquvchi qo‘llanmalari
- `.vscode/` - muharrir ishga tushirish profillari va sozlamalar
- `pyproject.toml` - qurilish metama’lumotlari va bog‘liqliklar
- `.gitignore` - versiya nazorati uchun e’tibordan chetda qoldiriladigan fayllar

## Boshlash

1. Virtual muhit yarating:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Paketni tahrir rejimida o‘rnating:
   ```bash
   python -m pip install -e .
   ```
3. Ishlab chiquvchi bog‘liqliklarni o‘rnating:
   ```bash
   python -m pip install -r requirements-dev.txt
   ```
4. Ilovani ishga tushiring:
   ```bash
   python -m envda --hello Envda
   ```
5. Testlarni bajaring:
   ```bash
   python -m pytest
   ```

## Ishlab chiqish

Muhitni sozlash, CLI foydalanishi va testlar bo‘yicha ko‘rsatmalar uchun `docs/development.md` fayliga qarang.

## Qayd

Ushbu kod bazasi paket kirish nuqtasini, `python -m envda` qo‘llab-quvvatlashini va `src/envda/app.py` dagi qayta ishlatiladigan ilova mantiqini o‘z ichiga oladi.
