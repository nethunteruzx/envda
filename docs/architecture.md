# Envda loyiha arxitekturasi

## Umumiy ma’lumot

Envda professional Python ilovasi sifatida `src` manba paket tuzilmasi, aniq CLI kirish nuqtalari va ishlab chiquvchi vositalari bilan yaratilgan.

## Asosiy komponentlar

- `src/envda/app.py` - loglash va chiqish fayli bilan birga ilova ishga tushirish mantiqi
- `src/envda/cli.py` - buyruq satri parametrlarini ajratish va kirish nuqtasini boshqarish
- `src/envda/__main__.py` - `python -m envda` uchun modul kirish nuqtasi
- `src/main.py` - to‘g‘ridan-to‘g‘ri skript bajarilishi uchun moslik qoplovi

## Ishlab chiquvchi vositalari

- `tests/` - asosiy ilova xatti-harakatlari uchun birlik testlari
- `docs/` - ishlab chiquvchi qo‘llanmalari va arxitektura qaydlari
- `.vscode/` - muharrir ishga tushirish profillari va ishchi fayl sozlamalari
- `requirements-dev.txt` - test va tekshirish uchun ishlab chiquvchi bog‘liqliklari

## Qurish va paketlash

- `pyproject.toml` metama’lumotlarni, paketni tanlashni va qurilish tizimini belgilaydi
- `setuptools` `src` tuzilishi manba izolyatsiyasini va toza importni ta’minlaydi

## Kelajakda kengaytirish

1. `src/envda/` ichida haqiqiy domenga yo‘naltirilgan modul qo‘shish
2. test va linter bosqichlari bilan CI/CD integratsiyasini kiritish
3. ishlab chiqarish uchun xavfsizlik, loglash va konfiguratsiya qatlamlarini qo‘shish
