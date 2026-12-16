# Запуск Ameli 2B / 4B / 9B на ноутбуках, ПК, Mac и смартфонах

Ниже собраны проверенные профили запуска, которые выжимают максимум скорости (`tok/s`) и экономят до 50% RAM/VRAM за счет трех встроенных оптимизаций:
1. **Flash Attention (`-fa on`) + KV-кэш `q8_0` (`-ctk q8_0 -ctv q8_0`)** - сокращает расход памяти на длинном контексте вдвое без потери качества.
2. **Встроенный Native MTP (`--spec-type draft-mtp --spec-draft-n-max 3`)** - `15` нативных тензоров спекулятивного декодирования внутри GGUF ускоряют генерацию на `+30..70%`.
3. **Мобильные и edge-кванты (`IQ4_XS`, `Q4_0` для ARM `i8mm/dotprod`, `Q4_K_M`) + компактный `mmproj-Q8_0`** - позволяют запускать `Ameli-2B` на смартфонах с 6 GB RAM (`1.63 GB` вместе с Vision), `Ameli-4B IQ4_XS` (`2.72 GB`, `Agent80 74/80`, `Fast 6/6` за `996 ms`) на 8 GB ноутбуках и `Ameli-9B Q4_0` (`5.83 GB`, `+19.7%` скорости) целиком в 8 GB VRAM.

## Матрица подбора модели под устройство

| Устройство | Рекомендуемая модель и квант | Вес файла | Vision (`mmproj`) | Контекст (`q8_0` KV) | Режим |
| --- | --- | --- | --- | --- | --- |
| **Смартфон 6 GB RAM** (iPhone 14/15, Android) | **`Ameli-2B IQ4_XS`** (`Agent80 59/80`) | `1.27 GB` | опц. | `4K` | `Fast` (`80.5 ms` TTFT) / агент |
| **Смартфон 8-12 GB RAM** (iPhone Pro, Snapdragon 8 Gen 3/Elite) | **`Ameli-2B Q4_0`** (`149 tok/s` ARM) или **`Ameli-4B IQ4_XS`** (`74/80`) | `1.27 GB` / `2.72 GB` | `mmproj-Q8_0` (`365 MB`) | `8K` | Баланс + Vision |
| **Ноутбук 8 GB RAM (CPU)** (Windows / Linux) | **`Ameli-4B IQ4_XS`** (`74/80`, `Fast 6/6`) или **`Ameli-2B Q4_K_M`** | `2.72 GB` / `1.35 GB` | `mmproj-Q8_0` (`367 MB`) | `16K` | `Fast` / Баланс |
| **Mac Apple Silicon 8 GB** (M1 / M2 / M3) | **`Ameli-4B Q4_K_M`** (`75/80`) или **`IQ4_XS`** (`74/80`) | `2.88 GB` / `2.72 GB` | `mmproj-Q8_0` (`367 MB`) | `16K` | Metal + Native MTP (`+52.9%` L4) |
| **Mac Apple Silicon 16-24 GB** (M1-M4) | **`Ameli-9B Q4_K_M`** (`v0.7-balanced`, `76/80`) | `6.20 GB` | `mmproj-Q8_0` (`624 MB`) / `BF16` | `32K-64K` | Metal + Native MTP |
| **ПК / игровой ноут 8 GB VRAM** (RTX 3060 Ti / 4060) | **`Ameli-9B Q4_0`** (`74/80`, `+19.7%` скорости) | `5.83 GB` | `mmproj-Q8_0` (`624 MB`) | `16K` | 100% в VRAM (`-ngl 99`) |
| **ПК / ноут 12-16 GB VRAM** (RTX 3060 12GB / 4070 / 4080) | **`Ameli-9B Q4_K_M`** (`v0.7-balanced`, `76/80`) | `6.20 GB` | `mmproj-BF16` (`922 MB`) | `64K-128K` | 100% в VRAM + MTP |
| **Рабочая станция 24+ GB VRAM** (RTX 3090 / 4090) | **`Ameli-9B Q8_0`** (`9.79 GB`) или **`Ameli-27B Q4_K_M`** (`78/80`) | `9.79 GB` / `17.72 GB` | `mmproj-BF16` | `128K` | Lossless Q8_0 |

## Живой A/B замер `Fast (no-think)` vs `Balanced (<think>)` (Colab T4, SSE)

Отключение `<think>` (`--reasoning-budget 0` / `enable_thinking: false`) для ежедневного чата, писем, SQL и короткого кода ускоряет первый видимый токен в **`9.2x-20.5x`**:

| Модель | `Fast` TTFT / Total / Pass | `Balanced (<think>)` TTFT / Total | Ускорение TTFT |
| --- | --- | --- | --- |
| **`Ameli-2B IQ4_XS`** (`1.27 GB`) | **`80.5 ms`** / `1 214 ms` / `5/6 (83.3%)` | `929.9 ms` / `1 746 ms` | **`11.6x`** |
| **`Ameli-4B IQ4_XS`** (`2.72 GB`) | **`136.9 ms`** / **`996 ms`** / **`6/6 (100%)`** | `1 260.0 ms` / `2 223 ms` | **`9.2x`** |
| **`Ameli-9B`** (edge 4-bit) | **`179.4 ms`** / `2 114 ms` / `5/6 (83.3%)` | `3 685.4 ms` / `5 023 ms` | **`20.5x`** |

## Автоподбор под ваш компьютер

```bash
python3 scripts/ameli_device_profile.py
```

Скрипт сам определит ОС, объем RAM/VRAM и Apple Silicon и выдаст точную команду запуска.

## Запуск на смартфоне (iOS / Android)

1. Установите **PocketPal AI** (iOS / Android) или **ChatterUI** (Android) на базе `llama.cpp`.
2. Скачайте **`smolnikov/Ameli-2B-GGUF`**:
   - Для максимальной скорости на Snapdragon / Apple A-series: **`Ameli-2B-Q4_0.gguf`** (использует нативное ARM `i8mm/dotprod` ускорение).
   - Для минимального веса на 6 GB RAM: **`Ameli-2B-IQ4_XS.gguf`** (`~1.2 GB`).
3. В настройках приложения включите:
   - `Flash Attention`: **ON**
   - `KV Cache Quantization`: **Q8_0** (ключ и значение)
   - `Context Length`: **4096** (6 GB RAM) или **8192** (8-12 GB RAM)
   - `Temperature`: **0.6**, `Top-P`: **0.95**
4. Для мгновенного ответа без длинного `<think>` передавайте `--reasoning-budget 0` (или выключайте Reasoning в меню приложения).
