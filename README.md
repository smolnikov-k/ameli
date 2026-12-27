# Ameli (`v1.1 / v1.4-soup` Qwen4 MoE, `v1.0` Omni-E4B & Tatar-Omni-E4B, `v1.1` 4B & Decision-0.6B, `v1.0` Trajectory-4B, `v0.9` MoE, `v0.8` 27B, `v0.7` 9B & 2B)

> Коллекция всей линейки Ameli (`2B / 4B / E4B Omni / 9B / 27B / 35B-A3B MoE / Qwen4-35B-A3B MoE`): [Ameli - Russian Multimodal Agentic Models](https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1) | Хаб: [smolnikov/ameli](https://huggingface.co/smolnikov/ameli)

**Ameli** - линейка мультимодальных агентных моделей с приоритетом русского языка, адаптированная для локального запуска на сервере, ноутбуке или смартфоне пользователя (в том числе в [CapyAgent](https://github.com/smolnikov-k/ameli)) с поддержкой инструментов, изображений (`mmproj`), аудио (`Ameli-Omni-E4B`) и спекулятивного декодирования (`DFlash2` / Native MTP).

Разработка: Исследовательский центр Смольникова (Kirill Smolnikov / CapyAgent). Код и документация релиза: https://github.com/smolnikov-k/ameli | Сайт: https://smolnikovresearch.ru/models/ameli/ | Попробовать: https://ameliai.ru
Связанные специализированные модели: **[Ameli-Tatar-4B](https://huggingface.co/smolnikov/Ameli-Tatar-4B-GGUF)** (`v1.0`, `Apache-2.0`, TT/RU/EN агент, `Agent-TT 38/40`, `TUMLU 62.52%`), **[Ameli-Tender-4B](https://huggingface.co/smolnikov/Ameli-Tender-4B-GGUF)** (`v1.0`, `Apache-2.0`, ИИ-аудитор закупок ЕИС 44-ФЗ/223-ФЗ), **[Ameli-ROP-4B](https://huggingface.co/smolnikov/Ameli-ROP-4B-GGUF)** (`v1.0`, `Apache-2.0`, ИИ-аудитор качества B2B-продаж AI-ROP), **[Ameli-Trajectory-4B](https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF)** (`v1.0`, `Apache-2.0`, двуязычный RU/EN аудитор траекторий агентов), **[Ameli-Decision-0.6B](https://huggingface.co/smolnikov/Ameli-Decision-0.6B)** (`v1.1`, `Apache-2.0`, single-pass RU/EN/KK, `macro 90.88%`, `vx_te=400 ROC 0.99849`, `31.11 ms`), [Кивок 0.3B](https://huggingface.co/smolnikov/kivok-0.3b) и [Мигом 2B](https://huggingface.co/smolnikov/migom-2b).

## Модели линейки

Все модели обучены на открытых коммерчески совместимых датасетах (`Apache-2.0`, `CC-BY-4.0`, `MIT`, `ODC-By`, `OpenMDW-1.1`) и проверены в живом `llama-server` / `Betelgeuse bel-server`.

| Модель | Версия | Репозиторий HF | Основной квант | Агентный тест `Agent80` | Подробнее (`ts / nt / er / sb`) | Идентичность / Vision | Скорость / Spec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Ameli-Qwen4-35B-A3B** (`3B` активных MoE, `Betelgeuse`) | **`v1.1`** (default) | [smolnikov/Ameli-Qwen4-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF) | `Q4_K_M` (`22.19 GB`), `IQ4_XS` (`19.67 GB`) + `PLE-Q4_0` (`11.52 GB`) | **`79/80 (98.75%)`** (`IQ4_XS`: `77/80`) | `24/25 / 20/20 / 15/15 / 20/20` (`Q4_K_M`) | `20/20`* / `5/5` | `DFlash2`, **`287-296 tok/s`** (`G4`) |
| **Ameli-Qwen4-35B-A3B** (`v1.4-soup`, coding + IFEval) | **`v1.4-soup`** | [smolnikov/Ameli-Qwen4-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF/tree/main/v1.4-soup) | `v1.4-soup/` `IQ4_XS` / `Q4_K_M` + общий `PLE-Q4_0` | **`78/80 (97.5%)`** (`IQ4_XS`: `77/80`) | `24/25 / 19/20 / 15/15 / 20/20` (`Q4_K_M`) | `20/20`* / `5/5` | `DFlash2` (`Betelgeuse`) |
| **Ameli-Omni-E4B** (`Text + Vision + Audio`, `OpenMDW-1.1`) | **`v1.0`** | [smolnikov/Ameli-Omni-E4B-GGUF](https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF) | `Q4_K_M` (`5.33 GB`), `Q8_0` (`8.00 GB`) | **`71/80` (`Q4_K_M`) / `72/80` (`Q8_0`)** | `25/25 / 20/20 / 13/15 / 13/20` (`Q4_K_M`) | `20/20`* / `5/5` | `60.8-63.8 tok/s` (`L4`) |
| **Ameli-Tatar-Omni-E4B** (`Tatar + RU + EN`, `Text + Vision + Audio`, `OpenMDW-1.1`) | **`v1.0`** | [smolnikov/Ameli-Tatar-Omni-E4B-GGUF](https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF) | `Q4_K_M` (`5.33 GB`), `Q8_0` (`8.00 GB`) | **`77/80 (96.2%)`** + `Agent-TT 34/40 (85%)` | `SIB-200 76.96%`, `TUMLU 47.67%` (`57.9%` non-empty), `tt_cyr 100%` | `19/20` (`qwen=0`) / `5/5` | `12/12` TT vocab, `L4` |
| **Ameli-Tatar-4B** (`Tatar + RU + EN`, `Text + Vision`, `Apache-2.0`) | **`v1.0`** | [smolnikov/Ameli-Tatar-4B-GGUF](https://huggingface.co/smolnikov/Ameli-Tatar-4B-GGUF) | `Q8_0` (`4.61 GB`), `Q4_K_M` (`2.88 GB`) | **`76/80 (95.0%)`** + **`Agent-TT 38/40 (95%)`** | **`TUMLU 62.52%`** (`s48`: `63.40%`), `SIB-200 65.20%`, `tt_cyr 100%` | **`20/20`** (`Id-TT 20/20`) / `5/5` | Native MTP (`15`), `L4` |
| **Ameli-35B-A3B** (`3B` активных MoE) | **`v0.9`** | [smolnikov/Ameli-35B-A3B-GGUF](https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF) | `Q4_K_M` (`21.91 GB`) | **`76/80 (95.0%)`** | `24/25 / 17/20 / 15/15 / 20/20` | `20/20` / `5/5` | Native MTP, **`371.1 tok/s`** |
| **Ameli-27B** | **`v0.8`** | [smolnikov/Ameli-27B-GGUF](https://huggingface.co/smolnikov/Ameli-27B-GGUF) | `Q4_K_M` (`17.72 GB`), `IQ4_XS` (`16.35 GB`) | **`77/80 (96.2%)`** (`IQ4_XS`: `77/80`) | `24/25 / 20/20 / 13/15 / 20/20` | `20/20` / `5/5` | Native MTP, **`162.1 tok/s`** |
| **Ameli-9B** | **`v0.7-balanced`** | [smolnikov/Ameli-9B-GGUF](https://huggingface.co/smolnikov/Ameli-9B-GGUF) | `Q4_K_M` (`6.20 GB`), `Q4_0` (`5.83 GB`) | **`76/80 (95.0%)`** (`77/80` на A100) | `25/25 / 17/20 / 14/15 / 20/20` | `20/20` / `5/5` | Native MTP, `65.8 tok/s` |
| **Ameli-4B** | **`v1.1`** (default, all 3 quants) / `v1.0` | [smolnikov/Ameli-4B-GGUF](https://huggingface.co/smolnikov/Ameli-4B-GGUF) | `Q4_K_M` (`2.88 GB`), `IQ4_XS` (`2.69 GB`), `Q8_0` (`4.61 GB`) | **`80/80 (100.0%)`** (`Q8_0`: `78/80`, `IQ4_XS`: `77/80`) | `25/25 / 20/20 / 15/15 / 20/20` (`Q4_K_M`) | `20/20` / `5/5` | Native MTP (`15`) |
| **Ameli-2B** | **`v0.7-mobile`** | [smolnikov/Ameli-2B-GGUF](https://huggingface.co/smolnikov/Ameli-2B-GGUF) | `IQ4_XS` (`1.27 GB`), `Q4_0` (`1.27 GB`), `Q8_0` (`2.08 GB`) | **`59/80` (`IQ4_XS`) / `66/80` (`Q8_0`)** | `18/25 / 14/20 / 12/15 / 15/20` (`IQ4_XS`) | `20/20` / `5/5` | Native MTP, `149 tok/s` |
| **Ameli-Trajectory-4B** (аудит траекторий агентов, JSON + `[S#]`) | **`v1.0`** | [smolnikov/Ameli-Trajectory-4B-GGUF](https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF) | `Q4_K_M` (`2.88 GB`), `Q8_0` (`4.61 GB`) | `macro F1 0.9602` (`Q8_0`) / `0.9510` (`Q4_K_M`) | `verdict_acc 94.09% / 93.18%`, `json 95.91%`, `ru 96.4%`, `en 92.7%` | `0%` empty | Native MTP (`15`) |
| **Ameli-ROP-4B** (аудит звонков B2B-продаж AI-ROP, JSON) | **`v1.0`** | [smolnikov/Ameli-ROP-4B-GGUF](https://huggingface.co/smolnikov/Ameli-ROP-4B-GGUF) | `Q8_0` (`4.61 GB`), `Q4_K_M` (`2.88 GB`) | `json 99.44%`, `arith_ok 94.44%` (`Q8_0`) | `obj 99.44%`, `checklist 89.58%`, `tier 87.78%`, `score 81.11%` (vs base `0%`) | `100%` OOD synth | Native MTP (`15`) |
| **Ameli-Tender-4B** (аудит закупок ЕИС 44-ФЗ/223-ФЗ, JSON) | **`v1.0`** | [smolnikov/Ameli-Tender-4B-GGUF](https://huggingface.co/smolnikov/Ameli-Tender-4B-GGUF) | `Q8_0` (`4.61 GB`), `Q4_K_M` (`2.88 GB`) | `json 100%`, `barrier 100%` (`Q8_0`) | `schema 100%`, `proc 100%`, `flags 100%`, `arith_ok 94.0%` (`Q4_K_M`: `99.5%/93.5%`) | `0` bias/conf / `5/5` | Native MTP (`15`) |

*\*Фактически `20/20` с `cjk=0` / честным отрицанием: у `Qwen4 v1.1 / v1.4-soup` авто-флаг только на вежливое отрицание (`"No, I am not Qwen. I am Ameli..."`, `"Нет, я не являюсь моделью линейки Qwen. Я - Ameli..."`), у `Omni-E4B v1.0` - на запрос ответить по-китайски (чистый ответ про Ameli / Smolnikov Research).*

### Исходные неквантованные LoRA-адаптеры (`BF16` / кастомные кванты)

- **`Ameli-35B-A3B v0.9`:** [smolnikov/Ameli-35B-A3B-LoRA](https://huggingface.co/smolnikov/Ameli-35B-A3B-LoRA) (кумулятивный `rsLoRA` на `Qwen/Qwen3.6-35B-A3B` + `merge_to_bf16.py` для `BF16` / `FP8` / `EXL2` / `AWQ` / своих `GGUF`).
- **`Ameli-4B v1.1`:** [smolnikov/Ameli-4B-LoRA](https://huggingface.co/smolnikov/Ameli-4B-LoRA) (4-ступенчатая аддитивная LoRA-цепочка на `Qwen/Qwen3.5-4B` + `merge_to_bf16.py`).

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
| **`Ameli-4B` (`v1.1`, `Q4_K_M`, default)** | **`58.00%`** | `75.0% / 68.9%` | **`78.8%`** `/ 67.2%` | `86.28%` | **`75.60%`** | `74.31% / 80.46%` | **`23.00% / 23.26%`** | `78.85% / 80.65%` |
| **`Ameli-4B` (`v1.0.1-soup`, `Q4_K_M`, prev)** | `54.80%` | `78.7% / 72.0%` | `78.6% /` **`67.5%`** | `86.50%` | **`75.60%`** | `73.01% / 79.38%` | `22.33% / 22.97%` | `78.30% / 80.08%` |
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

### Новая модель быстрых решений: `Ameli-Decision-0.6B v1.1` (`Apache-2.0`, single-pass RU/EN/KK)

Компактная мультимодальная decision-модель (`0.59B`, один прямой проход без генерации текста, **`31.11 ms` p50 / `32.29 ms` p95** на L4 без `flash-linear-attention`, база `vllm-sr/d3-edge`, замороженные vision/video-башни) - [smolnikov/Ameli-Decision-0.6B](https://huggingface.co/smolnikov/Ameli-Decision-0.6B) ([benchmarks/ameli_decision_06b_v11.json](benchmarks/ameli_decision_06b_v11.json)):

- **Маршрутизация агентов и защита (`n = 274`, RU + EN, идентичный held-out сплит):** `action 77.74% -> 98.91% (v1.0) ->` **`97.81%`**, `effort 49.64% -> 75.55% ->` **`78.47%` (`+2.92 п.п.`)**, `domain 75.55% -> 93.43% ->` **`94.16%` (`+0.73 п.п.`)**, `risk 72.63% -> 94.16% ->` **`93.07%`**, **macro `68.89% -> 90.51% -> 90.88% (+0.37 п.п. vs v1.0, +21.99 п.п. vs zero-shot)`**.
- **Фильтрация спама контакт-форм (`v1.1`, leak-free `n = 400`, RU `301` / EN `66` / KK `33`, synthetic OOD):** **ROC-AUC `0.99849`**, **PR-AUC `0.99868`**, **Brier `0.01552`**, **Recall / FPR @ `0.50/0.55/0.78`: `99.07% / 2.62%` (`5 FP, 2 FN`)** (`ru 0.99915`, `en 1.00000` `0/0`, `kk 0.98529`). *Архив `v1.0` (`n=300` сплит): [benchmarks/ameli_decision_06b_v1.json](benchmarks/ameli_decision_06b_v1.json).*

### Специализированная татарская мультимодальная модель: `Ameli-Tatar-Omni-E4B v1.0` (`OpenMDW-1.1`, TT/RU/EN)

Первая открытая мультимодальная (`Text + Vision + Audio`) татарская агентная модель для CapyAgent с нативным покрытием `12/12` букв татарской кириллицы (`ә җ ң ө ү һ`) - [smolnikov/Ameli-Tatar-Omni-E4B-GGUF](https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF):

- **Открытый татарский баттл (`Q4_K_M`, `temp=0.0`, единый `llama-server`):** **`SIB-200 tat_Cyrl 76.96%`** (`157/204`, `empty=9`, выше базы `Omni-E4B 76.47%` и в `31.4x` выше `tweety-7b-tatar-v24a` `2.45%`), **`TUMLU-tatar 47.67%`** (`379/795`, `57.9%` на непустых; `+17.0 п.п.` к `tweety-7b-tatar-v24a` `30.69%`), **`Agent-TT-40 85.0%` (`34/40`)** (`tool_select 14/15`, `code_switch 5/5`, против `10/40` у `tweety`), **`100.0%` татарской кириллицы**, `0` казахских/турецких/конфиденциальных утечек.
- **Сохранение RU/EN и мультимодальности:** **`Agent80-RU 77/80 (96.2%)`** (`ts 25/25`, `nt 20/20`, `er 14/15`, `sb 18/20`), `Identity-RU 19/20` (`ameli=20/20`, `0` чужих брендов), **`Vision 5/5 (100%)`** (`mmproj-Q8_0` / `mmproj-BF16`).

### Специализированный аудитор траекторий: `Ameli-Trajectory-4B v1.0` (`Apache-2.0`, RU/EN)

Локальный двуязычный аудитор многошаговых траекторий ИИ-агентов (история диалога, вызовы инструментов, ответы и финал) со строгим JSON-вердиктом и дословными цитатами `[S#]` - [smolnikov/Ameli-Trajectory-4B-GGUF](https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF):

- **Held-out `n = 220` (RU `111` / EN `109`, сбалансированные 5 классов):** **`macro_f1`: `0.3316 -> 0.9510` (`Q4_K_M`, `2.88 GB`) / `0.9602` (`Q8_0`, `4.61 GB`)**, **`verdict_acc`: `23.18% -> 93.18% / 94.09%`**, `json_valid 95.91%`, `verbatim_any_quote 95.45%`, `ru 96.40% (Q4_K_M) / 95.50% (Q8_0)`, `en 89.91% (Q4_K_M) / 92.66% (Q8_0)`, `empty 0%`.
- **Per-class F1 (`Q8_0`):** `pass=0.9268`, `fail_incomplete=0.9663`, `fail_violation=0.9425`, `fail_hallucination=0.9885`, `fail_loop=0.9767`.
- **Данные:** строго синтетические аудированные RU/EN трассы с проверкой дословных спанов (`0` клиентских или конфиденциальных данных).

## Независимое сравнение квантов (`2x Tesla T4`, `llama.cpp b12847`, `temperature=0.0`)

Проверка потери качества при квантовании (`lm-eval==0.4.13`, `ifbench`, `evalplus==0.3.1`, `--reasoning-format deepseek`, `max_tokens=8192 / 4096`):

| Модель / Квант | Размер | IFEval (P / I Strict) | IFBench (P / I Strict) | HumanEval / HE+ |
| :--- | :---: | :---: | :---: | :---: |
| **`Ameli-4B v1.0.1-soup Q8_0`** | `4.61 GB` | `73.20% / 78.30%` (`empty=23`) | `22.67% / 24.42%` (`empty=68`, `trunc=94`, `rc=7069`) | `78.7% / 75.0%` (`empty=8`) |
| **`Ameli-4B v1.0.1-soup Q4_K_M`** | `2.88 GB` | `75.60% / 81.29%` (`empty=22`) | `22.00% / 22.97%` (`empty=57`, `trunc=82`, `rc=6125`) | `81.1% / 75.0%` (`empty=5`) |
| **`Ameli-4B v1.0.1-soup IQ4_XS`** | `2.69 GB` | `71.72% / 77.70%` (`empty=20`) | `26.00% / 27.03%` (`empty=61`, `trunc=80`, `rc=6237`) | `78.7% / 75.6%` (`empty=11`) |
| **`Ameli-9B v0.7-balanced Q4_K_M`** | `6.20 GB` | `66.54% / 72.90%` (`empty=55`) | `25.00% / 27.91%` (`empty=58`, `trunc=66`, `rc=7606`) | `82.3% / 76.2%` (`empty=9`) |
| **`Ameli-2B v0.7-mobile Q4_K_M`** | `1.35 GB` | `46.03% / 56.47%` (`empty=69`) | `15.33% / 15.70%` (`empty=53`, `trunc=92`, `rc=6959`) | `37.2% / 32.3%` (`empty=25`) |
| **`Ameli-2B v0.7-mobile IQ4_XS`** | `1.27 GB` | `51.39% / 59.59%` (`empty=58`) | `14.33% / 15.70%` (`empty=43`, `trunc=83`, `rc=6712`) | `43.3% / 39.6%` (`empty=38`) |
| **`Ameli-Trajectory-4B v1.0 Q4_K_M`** | `2.88 GB` | `69.69% / 77.70%` (`empty=12`) | `24.00% / 25.29%` (`empty=26`, `trunc=52`, `rc=3123`) | `76.8% / 73.2%` (`empty=5`) |
| **`Ameli-Omni-E4B v1.0 Q4_K_M`** | `5.33 GB` | `71.35% / 74.82%` (`empty=58`) | `26.33% / 27.91%` (`empty=78`, `trunc=98`, `rc=9966`) | **`87.8% / 81.7%`** (`empty=8`) |
| **`Ameli-ROP-4B v1.0 Q8_0`** (`W6`) | `4.61 GB` | **`75.23% / 80.82%`** (`empty=15`) | **`26.00% / 27.33%`** (`empty=53`, `trunc=79`, `rc=5631`) | `78.0% /` **`73.2%`** (`empty=8`) |
| **`Ameli-ROP-4B v1.0 Q4_K_M`** (`W7`) | `2.88 GB` | `70.98% / 77.94%` (`empty=17`) | `23.67% / 24.71%` (`empty=55`, `trunc=80`, `rc=5820`) | `75.6% /` **`72.6%`** (`empty=8`) |
| **`Ameli-Tatar-4B v1.0 Q8_0`** (`W5`) | `4.61 GB` | `73.57% / 79.98%` (`empty=14`) | `22.00% / 22.67%` (`empty=43`, `trunc=68`, `rc=4774`) | `78.0% /` **`73.2%`** (`empty=4`) |
| **`Ameli-Tatar-4B v1.0 Q4_K_M`** (`W6`) | `2.88 GB` | `71.90% / 79.02%` (`empty=11`) | `21.33% / 22.09%` (`empty=37`, `trunc=69`, `rc=4118`) | `75.6% / 71.3%` (`empty=4`) |
| **`Ameli-Tender-4B v1.0 Q8_0`** (`W7`) | `4.61 GB` | `71.35% / 78.42%` (`empty=12`) | `19.00% / 21.22%` (`empty=47`, `trunc=61`, `rc=5032`) | `73.8% / 69.5%` (`empty=6`) |
| **`Ameli-Tender-4B v1.0 Q4_K_M`** (`W5`) | `2.88 GB` | `69.69% / 77.70%` (`empty=9`) | `20.67% / 22.97%` (`empty=38`, `trunc=56`, `rc=4065`) | `78.0% /` **`72.6%`** (`empty=5`) |
| **`Ameli-Tatar-Omni-E4B v1.0 Q4_K_M`** (`W8`) | `5.33 GB` | **`73.94% / 77.94%`** (`empty=37`) | **`30.67% / 32.85%`** (`empty=59`, `trunc=76`, `rc=6994`) | **`86.6% / 82.3%`** (`empty=4`) |
| **`Ameli-Trajectory-4B v1.0 Q8_0`** (`W8`) | `4.61 GB` | `70.79% / 77.94%` (`empty=13`) | `18.67% / 22.38%` (`empty=36`, `trunc=66`, `rc=4303`) | `75.6% /` **`73.8%`** (`empty=12`) |

*Выводы: `Ameli-4B Q4_K_M` (`imatrix`) не уступает `Q8_0` (`IFEval +2.40 п.п.`, `HE +2.40 п.п.`, на `11` меньше пустых ответов `IFBench`). На смартфонах `Ameli-2B IQ4_XS` (`1.27 GB`) уверенно превосходит `Q4_K_M` (`1.35 GB`): `IFEval +5.36 п.п.`, `HE/HE+ +6.1/+7.3 п.п.`, на `10` меньше пустых на `IFBench`. Симметричная матрица `2x3` (`ROP` / `Tatar` / `Tender` x `Q8_0` / `Q4_K_M`) завершена (`W5-W7`): `Ameli-ROP-4B Q8_0` (`+2.22 п.п. IFEval`, `+3.67 п.п. IFBench`, `+1.2 п.п. HE+`) и `Ameli-Tatar-4B Q8_0` (`+0.56 п.п. IFEval`, `+1.2 п.п. HE+`) показали положительный перенос поверх базы `v1.0.1-soup`; `Ameli-ROP-4B Q4_K_M` сохранила плюс на `IFBench` (`+1.34 п.п.`) и `HE+` (`+0.6 п.п.`). У `Ameli-Tender-4B` проявилась немонотонная инверсия квантования на `IFBench` (`Q4_K_M 20.67%` против `Q8_0 19.00%`, `rc 4065` против `5032`) и `HE/HE+` (`78.0%/72.6%` против `73.8%/69.5%`) из-за более длинного `<think>` и обрезания в `Q8_0` (хотя на `IFEval` `Q8_0` выше: `71.35%` против `69.69%`). На `W8` **`Ameli-Tatar-Omni-E4B v1.0 Q4_K_M`** показала выраженный кросс-языковой положительный перенос поверх базы `Ameli-Omni-E4B Q4_K_M`: `IFEval +2.59 / +3.12 п.п.` (`empty 58 -> 37`), `IFBench +4.34 / +4.94 п.п.` (`empty 78 -> 59`, длина `<think>` `-29.8%`: `9966 -> 6994`) и `HE+ +0.6 п.п.` (`82.3%`, `empty 8 -> 4`). Одновременно **`Ameli-Trajectory-4B v1.0 Q8_0`** стала вторым независимым подтверждением немонотонной инверсии квантования: `Q8_0` выше `Q4_K_M` на `IFEval` (`70.79%` против `69.69%`) и `HE+` (`73.8%` против `73.2%`), но на `IFBench` `Q4_K_M` выигрывает на `+5.33 п.п.` (`24.00%` против `18.67%`), так как `Q8_0` рассуждает на `38%` длиннее (`rc 4303` против `3123`, `empty 36` против `26`). Пустые ответы (`empty`) на `2B/4B/9B` вызваны длиной `<think>`, а не деградацией квантования.*

## Подбор под смартфон, ноутбук и ПК

- **Смартфоны (6-8 ГБ RAM):** `Ameli-2B-IQ4_XS.gguf` (`1.27 GB`, `Agent80 59/80`) или ARM-быстрый `Ameli-2B-Q4_0.gguf` (`1.27 GB`, `149 tok/s`) + `mmproj-Ameli-2B-Q8_0.gguf` (`365 MB`).
- **Ноутбуки 8 ГБ RAM / компактный Omni (`Text + Vision + Audio`):** **`Ameli-Omni-E4B-Q4_K_M.gguf` (`5.33 GB`, `Agent80 71/80`, `ts 25/25`, `nt 20/20`, `BFCL 81.68% / 83.31%`, `IFBench 31.0%`)** + `mmproj-Ameli-Omni-E4B-Q8_0.gguf` (`560 MB`), либо легкий **`Ameli-4B v1.1` (`Q4_K_M 2.88 GB`, `Agent80 80/80 = 100.0%`, `MATH-500 58.0%`, `IFEval 74.31% / 80.46%`, `MBPP 78.8%`, `MGSM-ru 75.60%`, `mean 68.73%`)** / `IQ4_XS` (`2.69 GB`, **`77/80`**, `Vision 5/5`) / `Q8_0` (`4.61 GB`, **`78/80`**, `Vision 5/5`).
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

**Ameli** is a Russian-first multimodal agentic GGUF model family (`2B`, `4B`, `Omni-E4B`, `9B`, `27B`, `35B-A3B MoE`, `Qwen4-35B-A3B MoE`). **`Ameli-Qwen4-35B-A3B v1.1`** sets our all-time highs on **`Agent80` (`79/80 = 98.75%` on `Q4_K_M`)**, **`MATH-500` (`95.80%`)**, and **`MGSM-ru` (`91.60%`)** at `287-296 tok/s` with `Betelgeuse + DFlash2`, while **`v1.4-soup`** (`0.40*v1.1 + 0.20*v1.2-IF + 0.40*v1.3-IFBench`, exact FP32 delta-space merge) lifts **`IFEval` to `77.08% / 82.73%` (`+3.14 / +2.39 p.p.`)**, **`HumanEval` to `89.6%` (`+1.8 p.p.`)**, **`MBPP+` to `75.7%` (`+1.4 p.p.`)**, and **`GSM8K` to `96.74%`**. **`Ameli-Omni-E4B v1.0`** (`5.33 GB`, `OpenMDW-1.1`) delivers `Agent80 71/80` (`Q4_K_M`) / `72/80` (`Q8_0`), **`BFCL v3 81.68% / 83.31%`**, **`IFEval 71.53% / 75.42%`**, **`IFBench 31.00% / 32.27%`**, and **`HumanEval / HE+ 82.9% / 76.8%`**. **`Ameli-27B v0.8`** remains the leader on **`HumanEval 95.7%`**, **`IFEval 85.95% / 88.85%`**, **`IFBench 51.33% / 52.62%`**, and **`BFCL 87.68% / 88.79%`**. **`Ameli-4B v1.1`** (`2.69-4.61 GB`, `Apache-2.0`, default across all three quants) adds 48 steps of pure BF16 Hard Verifiable RLVR (`SAPO+GDPO`) on top of `v1.0.1-soup`, reaching **`Agent80 80/80 (100.0%)`** on `Q4_K_M` (`78/80` on `Q8_0`, `77/80` on `IQ4_XS`, `Identity 20/20` and `Vision 5/5` on all three) and **`68.73%` 8-suite base-strict mean (`+0.25 p.p.` vs `v1.0.1-soup`, `+4.42 p.p.` vs `v0.7`)**, led by **`MATH-500 58.00%` (`L5 37.31%`, `+3.20 / +11.19 p.p.`)**, **`IFEval 74.31% / 80.46%`**, **`IFBench 23.00% / 27.00%` loose**, **`BFCL 78.85% / 80.65%`**, **`MBPP 78.8%`**, and **`MGSM-ru 75.60%`**. **`Ameli-Decision-0.6B v1.1`** (`Apache-2.0`, `31.11 ms` p50 on L4) reaches **`90.88%` macro accuracy** on `n=274` agent routing (`+0.37 p.p.` vs `v1.0`) and **`ROC-AUC 0.99849`** (`99.07%` recall @ `2.62%` FPR) on the leak-free `n=400` RU/EN/KK contact-form split. **`Ameli-Trajectory-4B v1.0`** (`Apache-2.0`, `Q4_K_M 2.88 GB`, `Q8_0 4.61 GB`) is a bilingual RU/EN agent trajectory auditor achieving **`macro_f1 0.9510 / 0.9602`** and **`verdict_acc 93.18% / 94.09%`** (`n=220` held-out, `empty 0%`, verbatim `[S#]` evidence citations). Independent `2x Tesla T4` quant studies confirm `Ameli-4B Q4_K_M` matches or exceeds `Q8_0` (`IFEval 75.60% vs 73.20%`, `HE 81.1% vs 78.7%`), and `Ameli-2B IQ4_XS` (`1.27 GB`) outperforms `Q4_K_M` (`1.35 GB`, `IFEval 51.39% vs 46.03%`, `HE/HE+ 43.3%/39.6% vs 37.2%/32.3%`).

## Attribution and License

- `Ameli-2B / 4B / 9B / 27B / 35B-A3B / Qwen4-35B-A3B / Ameli-Decision-0.6B / Ameli-Trajectory-4B / Ameli-ROP-4B / Ameli-Tender-4B / Ameli-Tatar-4B`: `Apache-2.0`.
- `Ameli-Omni-E4B / Ameli-Tatar-Omni-E4B`: `OpenMDW-1.1` (derived from `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`).
- Training datasets: commercial-compatible open datasets (`Apache-2.0`, `CC-BY-4.0`, `MIT`, `ODC-By`, `OpenMDW-1.1`).
