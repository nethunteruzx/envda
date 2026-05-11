# Ishlab chiqish qo‘llanmasi

## Muhitni sozlash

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

## Ilovani ishga tushirish

```bash
python -m envda --hello Envda
```

## Testlar

```bash
python -m pytest
```

## Loyihaning tuzilishi

- `src/envda/` - paket manba kodi
- `tests/` - birlik testlari qamrovi
- `docs/` - arxitektura va ishlab chiquvchi qo‘llanmalari
