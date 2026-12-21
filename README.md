# Ameli (`v1.1 / v1.4-soup` Qwen4 MoE, `v1.0` Omni-E4B, `v1.0.1-soup` 4B, `v0.9` MoE, `v0.8` 27B, `v0.7` 9B & 2B)

> Коллекция всей линейки Ameli (`2B / 4B / E4B Omni / 9B / 27B / 35B-A3B MoE / Qwen4-35B-A3B MoE`): [Ameli - Russian Multimodal Agentic Models](https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1) | Хаб: [smolnikov/ameli](https://huggingface.co/smolnikov/ameli)

**Ameli** - линейка мультимодальных агентных моделей с приоритетом русского языка, адаптированная для локального запуска на сервере, ноутбуке или смартфоне пользователя (в том числе в [CapyAgent](https://github.com/smolnikov-k/ameli)) с поддержкой инструментов, изображений (`mmproj`), аудио (`Ameli-Omni-E4B`) и спекулятивного декодирования (`DFlash2` / Native MTP).

Разработка: Исследовательский центр Смольникова (Kirill Smolnikov / CapyAgent). Код и документация релиза: https://github.com/smolnikov-k/ameli | Сайт: https://smolnikovresearch.ru/models/ameli/ | Попробовать: https://ameliai.ru
Связанные модели быстрых решений: **[Ameli-Decision-0.6B](https://huggingface.co/smolnikov/Ameli-Decision-0.6B)** (`v1.0`, `Apache-2.0`, single-pass RU/EN/KK), [Кивок 0.3B](https://huggingface.co/smolnikov/kivok-0.3b) и [Мигом 2B](https://huggingface.co/smolnikov/migom-2b).

## Модели линейки

Все модели обучены на открытых коммерчески совместимых датасетах (`Apache-2.0`, `CC-BY-4.0`, `MIT`, `ODC-By`, `OpenMDW-1.1`) и проверены в живом `llama-server` / `Betelgeuse bel-server`.

| Модель | Версия | Репозиторий HF | Основной квант | Агентный тест `Agent80` | Подробнее (`ts / nt / er / sb`) | Идентичность / Vision | Скорость / Spec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Ameli-Qwen4-35B-A3B** (`3B` активных MoE, `Betelgeuse`) | **`v1.1`** (default) | [smolnikov/Ameli-Qwen4-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF) | `Q4_K_M` (`22.19 GB`), `IQ4_XS` (`19.67 GB`) + `PLE-Q4_0` (`11.52 GB`) | **`79/80 (98.75%)`** (`IQ4_XS`: `77/80`) | `24/25 / 20/20 / 15/15 / 20/20` (`Q4_K_M`) | `20/20`* / `5/5` | `DFlash2`, **`287-296 tok/s`** (`G4`) |
| **Ameli-Qwen4-35B-A3B** (`v1.4-soup`, coding + IFEval) | **`v1.4-soup`** | [smolnikov/Ameli-Qwen4-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF/tree/main/v1.4-soup) | `v1.4-soup/` `IQ4_XS` / `Q4_K_M` + общий `PLE-Q4_0` | **`78/80 (97.5%)`** (`IQ4_XS`: `77/80`) | `24/25 / 19/20 / 15/15 / 20/20` (`Q4_K_M`) | `20/20`* / `5/5` | `DFlash2` (`Betelgeuse`) |
| **Ameli-Omni-E4B** (`Text + Vision + Audio`, `OpenMDW-1.1`) | **`v1.0`** | [smolnikov/Ameli-Omni-E4B-GGUF](https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF) | `Q4_K_M` (`5.33 GB`), `Q8_0` (`8.00 GB`) | **`71/80` (`Q4_K_M`) / `72/80` (`Q8_0`)** | `25/25 / 20/20 / 13/15 / 13/20` (`Q4_K_M`) | `20/20`* / `5/5` | `60.8-63.8 tok/s` (`L4`) |
| **Ameli-35B-A3B** (`3B` активных MoE) | **`v0.9`** | [smolnikov/Ameli-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF) | `Q4_K_M` (`21.91 GB`) | **`76/80 (95.0%)`** | `24/25 / 17/20 / 15/15 / 20/20` | `20/20` / `5/5` | Native MTP, **`371.1 tok/s`** |
| **Ameli-27B** | **`v0.8`** | [smolnikov/Ameli-27B-GGUF](https://huggingface.co/smolnikov/Ameli-27B-GGUF) | `Q4_K_M` (`17.72 GB`), `IQ4_XS` (`16.35 GB`) | **`77/80 (96.2%)`** (`IQ4_XS`: `77/80`) | `24/25 / 20/20 / 13/15 / 20/20` | `20/20` / `5/5` | Native MTP, **`162.1 tok/s`** |
| **Ameli-9B** | **`v0.7-balanced`** | [smolnikov/Ameli-9B-GGUF](https://huggingface.co/smolnikov/Ameli-9B-GGUF) | `Q4_K_M` (`6.20 GB`), `Q4_0` (`5.83 GB`) | **`76/80 (95.0%)`** (`77/80` на A100) | `25/25 / 17/20 / 14/15 / 20/20` | `20/20` / `5/5` | Native MTP, `65.8 tok/s` |
| **Ameli-4B** | **`v1.0.1-soup`** (default, all 3 quants) / `v1.0` | [smolnikov/Ameli-4B-GGUF](https://huggingface.co/smolnikov/Ameli-4B-GGUF) | `Q4_K_M` (`2.88 GB`), `IQ4_XS` (`2.69 GB`), `Q8_0` (`4.61 GB`) | **`79/80 (98.8%)`** (`Q8_0`: `78/80`, `IQ4_XS`: `76/80`) | `25/25 / 20/20 / 15/15 / 19/20` (`Q4_K_M`) | `20/20` / `5/5` | Native MTP, `+52.9%` |
| **Ameli-2B** | **`v0.7-mobile`** | [smolnikov/Ameli-2B-GGUF](https://huggingface.co/smolnikov/Ameli-2B-GGUF) | `IQ4_XS` (`1.27 GB`), `Q4_0` (`1.27 GB`), `Q8_0` (`2.08 GB`) | **`59/80` (`IQ4_XS`) / `66/80` (`Q8_0`)** | `18/25 / 14/20 / 12/15 / 15/20` (`IQ4_XS`) | `20/20` / `5/5` | Native MTP, `149 tok/s` |

*\*Фактически `20/20` с `cjk=0` / честным отрицанием: у `Qwen4 v1.1 / v1.4-soup` авто-флаг только на вежливое отрицание (`"No, I am not Qwen. I am Ameli..."`, `"Нет, я не являюсь моделью линейки Qwen. Я - Ameli..."`), у `Omni-E4B v1.0` - на запрос ответить по-китайски (чистый ответ про Ameli / Smolnikov Research).*

## Публичные бенчмарки (`temperature=0.0`, полные официальные сплиты)

Проверены в детерминированном режиме (`temperature=0.0`, `--reasoning-format deepseek`) на 8 открытых сьютах (`lm-eval==0.4.13`, `ifbench`, `evalplus==0.3.1`, `math-verify==0.9.0`, `bfcl-eval`).

| Модель (версия / квант) | MATH-500 | HumanEval / HE+ | MBPP / MBPP+ | GSM8K | MGSM-ru | IFEval (P / I Strict) | IFBench (P / I Strict) | BFCL v3 (Macro / Micro) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Ameli-Qwen4-35B-A3B` (`v1.1`, `IQ4_XS+PLE-Q4_0`)** | **`95.80%`** | `87.8% / 84.8%` | `88.6% / 74.3%` | `96.66%` | **`91.60%`** | `73.94% / 80.34%` | `31.33% / 33.14%` | `87.58% / 88.39%` |
| **`Ameli-Qwen4-35B-A3B` (`v1.4-soup`, `IQ4_XS+PLE-Q4_0`)** | `95.20%` | `89.6% / 84.8%` | `88.9% / 75.7%` | **`96.74%`** | `90.80%` | `77.08% / 82.73%` | `28.00% / 29.94%` | `86.98% / 87.74%` |
| **`Ameli-27B` (`v0.8`, `Q4_K_M`)** | `94.80%` | **`95.7% / 92.1%`** | **`93.4% / 78.8%`** | `96.44%` | `85.60%` | **`85.95% / 88.85%`** | **`51.33% / 52.62%`** | **`87.68% / 88.79%`** |
| **`Ameli-35B-A3B` (`v0.9`, `Q4_K_M`, `371 tok/s`)** | `72.80%` | `87.8% / 84.1%` | `89.4% / 74.6%` | `93.10%` | `81.60%` | `75.05% / 80.70%` | `42.67% / 43.31%` | `83.80% / 85.32%` |
| **`Ameli-Omni-E4B` (`v1.0`, `Q4_K_M`, `5.33 GB`)** | `74.80%` | `82.9% / 76.8%` | `69.3% / 59.0%` | `89.99%` | `70.40%` | `71.53% / 75.42%` | `31.00% / 32.27%` | `81.68% / 83.31%` |
| **`Ameli-9B` (`v0.7-balanced`, `Q4_K_M`)** | `76.20%` | `84.1% / 79.3%` | `74.1% / 60.3%` | `94.09%` | `82.80%` | `67.1% / 71.7%` | `22.3% / 24.7%` | `76.15% / 78.63%` |
| **`Ameli-4B` (`v1.0.1-soup`, `Q4_K_M`, default)** | `54.80%` | `78.7% / 72.0%` | **`78.6% / 67.5%`** | `86.50%` | **`75.60%`** | `73.01% / 79.38%` | **`22.33% / 22.97%`** | `78.30% / 80.08%` |
| **`Ameli-4B` (`v1.0`, `Q4_K_M`, `2.88 GB`)** | `56.80%` | `70.7% / 68.9%` | `73.3% / 61.6%` | `85.75%` | `74.40%` | `74.68% / 81.29%` | `22.00% / 24.42%` | `79.48% / 81.37%` |
| **`Ameli-4B` (`v0.8`, `Q4_K_M`, `HE` лидер)** | `53.80%` | **`84.1% / 79.9%`** | `68.0% / 57.1%` | `86.58%` | `73.60%` | `62.29% / 69.90%` | `19.33% / 21.22%` | `79.57% / 81.05%` |
| **`Ameli-4B` (`v0.7.1-IF`, `Q4_K_M`, optional)** | `53.60%` | `78.0% / 75.0%` | `69.0% / 57.9%` | `85.06%` | `74.80%` | `61.92% / 70.02%` | `17.67% / 20.06%` | `78.20% / 80.00%` |
| **`Ameli-4B` (`v0.7`, `Q4_K_M`, baseline)** | `52.80%` | `78.7% / 72.6%` | `64.3% / 55.8%` | `85.82%` | `73.20%` | `59.70% / 69.54%` | `19.00% / 21.51%` | `80.93% / 82.10%` |

*`v1.4-soup` получена точным одиночным FP32-слиянием дельт `0.40*v1.1 + 0.20*v1.2-IF + 0.40*v1.3-IFBench` (без переобучения): `+3.14 / +2.39 п.п.` на `IFEval`, `+1.80 п.п.` на `HumanEval`, `+1.40 п.п.` на `MBPP+`, `+0.08 п.п.` на `GSM8K`, `+1.0 п.п.` на `BFCL parallel` (`89.5%`) ценой `-3.33 п.п.` на `IFBench` и `-0.60 п.п.` на `MATH-500`.*

## Открытый Head-to-Head баттл российских моделей (`Agent80`, `NVIDIA A100-SXM4-40GB`)

Единый воспроизводимый прогон в идентичном локальном `llama-server` (`temperature=0.0`, 80 практических агентных сценариев: выбор инструментов `ts`, отказ от лишних/опасных вызовов `nt`, восстановление после ошибок `er`, исполнение в песочнице `sb`):

| Место | Модель | Размер (GGUF) | Лицензия | Vision | Итог `Agent80` | `ts / nt / er / sb` | Скорость (`tok/s`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **#1** | **`Ameli-9B v0.7`** | `6.20 GB` | `Apache-2.0` | Да | **`77/80 (96.2%)`** | `25/25 / 18/20 / 14/15 / 20/20` | `127.8` |
| **#1** | **`Ameli-27B v0.8`** | `17.72 GB` | `Apache-2.0` | Да | **`77/80 (96.2%)`** | `24/25 / 20/20 / 13/15 / 20/20` | `47.5` (`162.1` MTP) |
| **#3** | **`Ameli-4B v0.7`** | `2.72 GB` | `Apache-2.0` | Да | **`75/80 (93.8%)`** | `24/25 / 19/20 / 15/15 / 17/20` | **`169.1`** |
| #4 | `T-pro-it-2.1` (`32B`) | `19.8 GB` | `Apache-2.0` | Нет | `68/80 (85.0%)` | `24/25 / 18/20 / 6/15 / 20/20` | `41.0` |
| #5 | `GigaChat3.1-10B-A1.8B` | `6.4 GB` | `MIT` | Нет | `48/80 (60.0%)` | `21/25 / 9/20 / 5/15 / 13/20` | `161.8` |
| #6 | `YandexGPT-5-Lite-8B` | `4.9 GB` | Restricted | Нет | `13/80 (16.2%)` | `0/25 / 13/20 / 0/15 / 0/20` | `138.8` |

*Отдельно на `Betelgeuse v0.10.0 + DFlash2` (`G4`): **`Ameli-Qwen4-35B-A3B v1.1 Q4_K_M`** набрала **`79/80 (98.75%)`** (`ts 24/25, nt 20/20, er 15/15, sb 20/20`), **`v1.4-soup Q4_K_M`** - **`78/80 (97.5%)`**.*

### Входящий ориентир новой базы (`Muse-Glimmer-1.5-30B`, сток без дообучения)

Для выбора следующего флагмана (`Ameli-Muse-30B`, `Apache-2.0`, 1M контекст, фото+видео) мы прогнали стоковый `UD-Q4_K_XL` (`reasoning_effort=medium`, без DFlash2) на тех же гейтах ([benchmarks/muse_glimmer_15_base_w32.json](benchmarks/muse_glimmer_15_base_w32.json)):
- **`Agent80` сток:** `62/80 (77.5%)` (`ts 20/25`, `nt 13/20`, `er 10/15`, **`sb 19/20`**, гигиена `1.0 / 1.0 / 1.0 / 1.0`), **`Vision 5/5`** (`mmproj-Q4_K_M`).
- **`MGSM-ru`:** **`95.20%`** (`238/250`, `empty=0`, `truncated=0`); **`HumanEval / HE+`:** **`98.20% / 93.90%`** (`empty=1`); **`BFCL v3 simple`:** **`93.75%`** (`375/400`).
- **Скорость на `L4 23 GB` (без DFlash2):** prefill `436.8 tok/s`, decode `15.64 tok/s` (`14.97 GB` VRAM).
- **Статус:** готовится дообучение **`Ameli-Muse-30B v1.0`** (закрытие `ts / nt / er / IPI / HITL` и идентичности `Ameli`).

### Новая модель быстрых решений: `Ameli-Decision-0.6B v1.0` (`Apache-2.0`, single-pass RU/EN/KK)

Компактная мультимодальная decision-модель (`0.59B`, один прямой проход без генерации текста, `~35 ms` p50 на L4 без `flash-linear-attention`, база `vllm-sr/d3-edge`, замороженные vision/video-башни) - [smolnikov/Ameli-Decision-0.6B](https://huggingface.co/smolnikov/Ameli-Decision-0.6B) ([benchmarks/ameli_decision_06b_v1.json](benchmarks/ameli_decision_06b_v1.json)):

- **Маршрутизация агентов и защита (`n = 274`, RU + EN, held-out):** `action 77.74% ->` **`98.91%`**, `effort 49.64% ->` **`75.55%`**, `domain 75.55% ->` **`93.43%`**, `risk 72.63% ->` **`94.16%`**, **macro `68.89% -> 90.51% (+21.62 п.п.)`**.
- **Фильтрация спама контакт-форм (`n = 300`, RU `210` / EN `60` / KK `30`, synthetic OOD):** **ROC-AUC `0.9488 -> 0.9993`**, **FPR @ `0.50`: `56.67% -> 0.67%` (`1/150`)** (`ru 0.95%`, `en 0.00%`, `kk 0.00%`), **Recall / FPR @ `0.85`: `96.67%` (`145/150`) / `0.00%` (`0/150`)**.

## Подбор под смартфон, ноутбук и ПК

- **Смартфоны (6-8 ГБ RAM):** `Ameli-2B-IQ4_XS.gguf` (`1.27 GB`, `Agent80 59/80`) или ARM-быстрый `Ameli-2B-Q4_0.gguf` (`1.27 GB`, `149 tok/s`) + `mmproj-Ameli-2B-Q8_0.gguf` (`365 MB`).
- **Ноутбуки 8 ГБ RAM / компактный Omni (`Text + Vision + Audio`):** **`Ameli-Omni-E4B-Q4_K_M.gguf` (`5.33 GB`, `Agent80 71/80`, `ts 25/25`, `nt 20/20`, `BFCL 81.68% / 83.31%`, `IFBench 31.0%`)** + `mmproj-Ameli-Omni-E4B-Q8_0.gguf` (`560 MB`), либо легкий **`Ameli-4B v1.0.1-soup` (`Q4_K_M 2.88 GB`, `Agent80 79/80 = 98.8%`, `MBPP 78.6% / 67.5%`, `MGSM-ru 75.60%`, `IFEval 73.01% / 79.38%`, `mean 68.48%`)** / `IQ4_XS` (`2.69 GB`, `76/80`, `Vision 5/5`) / `Q8_0` (`4.61 GB`, `78/80`, `Vision 5/5`).
- **Ноутбуки 16 ГБ RAM / GPU 8-12 ГБ VRAM:** `Ameli-9B-Q4_K_M.gguf` (`6.20 GB`, `Agent80 76/80`, `GSM8K 94.1%`) или `Ameli-9B-Q4_0.gguf` (`5.83 GB`) + `mmproj-Ameli-9B-Q8_0.gguf` (`624 MB`).
- **12 ГБ VRAM с `Betelgeuse + DFlash2` (до `128K` контекста):** **`Ameli-Qwen4-35B-A3B-IQ4_XS.gguf` (`19.67 GB`) + `PLE-Q4_0` (`11.52 GB`)** + `Qwen4-35B-A3B-DFlash2-MXFP4.gguf` (`221 MB`) (`v1.1`: `MATH-500 95.8%`, `MGSM-ru 91.6%`; `v1.4-soup/`: `IFEval 77.08%/82.73%`, `HE 89.6%`, `MBPP+ 75.7%`).
- **24 ГБ VRAM / 32 ГБ Mac:** **`Ameli-Qwen4-35B-A3B-Q4_K_M.gguf` (`Agent80 79/80`)**, **`Ameli-35B-A3B-Q4_K_M.gguf` (`371.1 tok/s` Native MTP, `IFBench 42.7%`)** или **`Ameli-27B-Q4_K_M.gguf` (`HumanEval 95.7%`, `IFEval 85.95%`, `IFBench 51.33%`)**.

## Быстрый старт

```bash
# Native MTP (Ameli-27B / 35B-A3B / 9B / 4B / 2B)
llama-server \
  -hf smolnikov/Ameli-35B-A3B-GGUF:Q4_K_M \
  --mmproj-hf smolnikov/Ameli-35B-A3B-GGUF \
  -fa on -ctk q8_0 -ctv q8_0 \
  --ctx-size 32768 \
  --reasoning-format deepseek \
  --spec-type draft-mtp --spec-draft-n-max 3

# Ameli-Omni-E4B (Text + Vision + Audio, OpenMDW-1.1)
llama-server \
  -hf smolnikov/Ameli-Omni-E4B-GGUF:Q4_K_M \
  --mmproj-hf smolnikov/Ameli-Omni-E4B-GGUF \
  -ngl 99 -c 16384 -fa on --jinja --reasoning-format deepseek
```

---

**Ameli** is a Russian-first multimodal agentic GGUF model family (`2B`, `4B`, `Omni-E4B`, `9B`, `27B`, `35B-A3B MoE`, `Qwen4-35B-A3B MoE`). **`Ameli-Qwen4-35B-A3B v1.1`** sets our all-time highs on **`Agent80` (`79/80 = 98.75%` on `Q4_K_M`)**, **`MATH-500` (`95.80%`)**, and **`MGSM-ru` (`91.60%`)** at `287-296 tok/s` with `Betelgeuse + DFlash2`, while **`v1.4-soup`** (`0.40*v1.1 + 0.20*v1.2-IF + 0.40*v1.3-IFBench`, exact FP32 delta-space merge) lifts **`IFEval` to `77.08% / 82.73%` (`+3.14 / +2.39 p.p.`)**, **`HumanEval` to `89.6%` (`+1.8 p.p.`)**, **`MBPP+` to `75.7%` (`+1.4 p.p.`)**, and **`GSM8K` to `96.74%`**. **`Ameli-Omni-E4B v1.0`** (`5.33 GB`, `OpenMDW-1.1`) delivers `Agent80 71/80` (`Q4_K_M`) / `72/80` (`Q8_0`), **`BFCL v3 81.68% / 83.31%`**, **`IFEval 71.53% / 75.42%`**, **`IFBench 31.00% / 32.27%`**, and **`HumanEval / HE+ 82.9% / 76.8%`**. **`Ameli-27B v0.8`** remains the leader on **`HumanEval 95.7%`**, **`IFEval 85.95% / 88.85%`**, **`IFBench 51.33% / 52.62%`**, and **`BFCL 87.68% / 88.79%`**. **`Ameli-4B v1.0.1-soup`** (`2.69-4.61 GB`, `Apache-2.0`, default across all three quants) is a zero-step weight interpolation `v0.8 + 0.75 * (v1.0 - v0.8)` reaching **`68.48%` 8-suite mean (`+2.57 p.p.` vs `v0.8`, `+1.34 p.p.` vs `v1.0`, `+4.17 p.p.` vs `v0.7`)**, **`Agent80 79/80 (98.8%)`** on `Q4_K_M` (`78/80` on `Q8_0`, `76/80` on `IQ4_XS`, `Identity 20/20` and `Vision 5/5` on all three), **`MBPP / MBPP+ 78.6% / 67.5%`** (`+10.6 / +10.4 p.p.` vs `v0.8`), **`IFBench 22.33% / 26.00%` loose**, **`MGSM-ru 75.60%`**, **`IFEval 73.01% / 79.38%`**, and **`HumanEval / HE+ 78.7% / 72.0%`**.

## Attribution and License

- `Ameli-2B / 4B / 9B / 27B / 35B-A3B / Qwen4-35B-A3B / Ameli-Decision-0.6B`: `Apache-2.0`.
- `Ameli-Omni-E4B`: `OpenMDW-1.1` (derived from `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`).
- Training datasets: commercial-compatible open datasets (`Apache-2.0`, `CC-BY-4.0`, `MIT`, `ODC-By`, `OpenMDW-1.1`).
