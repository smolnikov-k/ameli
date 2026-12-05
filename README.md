# Ameli (`v0.7-balanced` & `v0.7-mobile` / Edge-Optimized)

**Ameli** - линейка мультимодальных агентных моделей с приоритетом русского языка (`2B / 4B / 9B / 27B`, `Apache-2.0`), адаптированная для локального запуска на смартфонах, ноутбуках, ПК и серверах (включая [CapyAgent](https://github.com/smolnikov-k)) с поддержкой инструментов, изображений (`mmproj-Q8_0` / `BF16`) и встроенным Native MTP (`mtp.layers.0`, `--spec-type draft-mtp`).

Разработка: Kirill Smolnikov / CapyAgent. Сайт: https://smolnikovresearch.ru/models/ameli/

Связанные модели: [Кивок](https://huggingface.co/smolnikov/kivok-0.3b) и [Мигом](https://huggingface.co/smolnikov/migom-2b) - модели быстрых решений.

## Модели на Hugging Face

- Хаб линейки: https://huggingface.co/smolnikov/ameli
- **Ameli-27B (`v0.6-flagship`):** https://huggingface.co/smolnikov/Ameli-27B-GGUF (`Q4_K_M` `17.72 GB`, `Agent80 78/80 = 97.5%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-9B (`v0.7-balanced + edge`):** https://huggingface.co/smolnikov/Ameli-9B-GGUF (`Q4_K_M` `6.20 GB`, **`Agent80 76/80 = 95.0%`**; ARM-быстрый `Q4_0` `5.83 GB`, `74/80`, `+19.7%` скорости; `mmproj-Q8_0` `624 MB`, `Vision+MTP 5/5`)
- **Ameli-4B (`v0.6 + v0.7 edge`):** https://huggingface.co/smolnikov/Ameli-4B-GGUF (`Q4_K_M` `2.88 GB`, **`Agent80 75/80 = 93.8%`**; компактный `IQ4_XS` `2.72 GB`, **`74/80`**, `Fast 6/6` за `996 ms`; `mmproj-Q8_0` `367 MB`, `Vision+MTP 5/5`, `+52.9%` MTP на L4)
- **Ameli-2B (`v0.7-mobile`):** https://huggingface.co/smolnikov/Ameli-2B-GGUF (`IQ4_XS` `1.27 GB`, **`Agent80 59/80`**; ARM-быстрый `Q4_0` `1.27 GB`, **`149 tok/s`**; `Q8_0` `2.08 GB`, `66/80`; `mmproj-Q8_0` `365 MB`, полный комплект под смартфон = **`1.63 GB`**)

## Оптимизация под смартфоны, ноутбуки и ПК

Полное руководство по устройствам: [deploy/MOBILE_AND_LAPTOP.md](deploy/MOBILE_AND_LAPTOP.md) | Автоподборщик: [scripts/ameli_device_profile.py](scripts/ameli_device_profile.py)

| Устройство | Рекомендуемая модель и квант | Размер | Vision (`mmproj`) | Режим |
| --- | --- | --- | --- | --- |
| **Смартфон 6-8 GB RAM** | `Ameli-2B IQ4_XS` / `Q4_0` (ARM-fast) | `1.27 GB` | `mmproj-Q8_0` (`365 MB`) | `Fast` (`80.5 ms` TTFT) / агент |
| **Ноутбук 8 GB RAM / Mac M1-M3 8 GB** | `Ameli-4B IQ4_XS` / `Q4_K_M` | `2.72-2.88 GB` | `mmproj-Q8_0` (`367 MB`) | `Fast` (`136.9 ms` TTFT, `6/6`) / Баланс |
| **Mac 16 GB / GPU 8-12 GB VRAM** | `Ameli-9B Q4_0` (8 GB VRAM) / `Q4_K_M` (12+ GB) | `5.83-6.20 GB` | `mmproj-Q8_0` (`624 MB`) / `BF16` | `Fast` (`179.4 ms` TTFT) / `v0.7-balanced` |
| **ПК 24+ GB VRAM** | `Ameli-9B Q8_0` / `Ameli-27B Q4_K_M` | `9.79-17.72 GB` | `mmproj-BF16` | Full precision / Flagship |

### Живой A/B замер `Fast (no-think)` vs `Balanced (<think>)` (SSE, T4)

Отключение `<think>` (`--reasoning-budget 0` / `enable_thinking: false`) ускоряет первый видимый токен в **`9.2x-20.5x`**:

| Модель | `Fast` TTFT / Total / Pass | `Balanced (<think>)` TTFT / Total | Ускорение TTFT |
| --- | --- | --- | --- |
| **`Ameli-2B IQ4_XS`** (`1.27 GB`) | **`80.5 ms`** / `1 214 ms` / `5/6 (83.3%)` | `929.9 ms` / `1 746 ms` | **`11.6x`** |
| **`Ameli-4B IQ4_XS`** (`2.72 GB`) | **`136.9 ms`** / **`996 ms`** / **`6/6 (100%)`** | `1 260.0 ms` / `2 223 ms` | **`9.2x`** |
| **`Ameli-9B`** (edge 4-bit) | **`179.4 ms`** / `2 114 ms` / `5/6 (83.3%)` | `3 685.4 ms` / `5 023 ms` | **`20.5x`** |

## Публичные бенчмарки (`v0.6-flagship`, `temperature=0.0`, полные официальные сплиты)

Все 4 модели линейки `Ameli v0.6-flagship` проверены в детерминированном режиме (`temperature=0.0`, `--reasoning-format deepseek`, `max_tokens=4096`) на 7 признанных открытых сьютах (`lm-eval==0.4.13`, `evalplus==0.3.1`, `math-verify==0.9.0`, `bfcl-eval`). Полные результаты: [benchmarks_public_summary.json](benchmarks/v0.6-flagship/benchmarks_public_summary.json).

| Модель (квант) | IFEval (P-Strict / I-Strict) | HumanEval / HE+ | MBPP / MBPP+ | GSM8K | MATH-500 | MGSM-ru | BFCL v3 Non-Live (Macro / Micro) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Ameli-27B** (`Q4_K_M`) | `78.37%` / `78.66%` | `81.1%` / `75.6%` | `75.4%` / `64.0%` | `92.57%` | `71.6%` | `88.00%` | `78.18%` / `80.56%` |
| **Ameli-9B** (`Q4_K_M`, `v0.6`) | `71.72%` / `76.38%` | `91.5%` / `89.0%` | `88.6%` / `73.8%` | `93.33%` | `71.2%` | `80.00%` | `67.32%` / `71.61%` |
| **Ameli-4B** (`Q4_K_M`) | `61.18%` / `70.02%` | `79.3%` / `75.0%` | `66.9%` / `56.1%` | `86.13%` | `49.6%` | `71.20%` | `80.45%` / `81.69%` |
| **Ameli-2B** (`Q8_0`) | `48.43%` / `58.15%` | `40.9%` / `38.4%` | `38.6%` / `34.7%` | `67.32%` | `39.6%` | `47.60%` | `78.12%` / `79.68%` |

## Быстрый старт (`llama-server` / автоподборщик)

```bash
# Автоподбор модели и флагов под ваш компьютер
python3 scripts/ameli_device_profile.py

# Запуск с Flash Attention + KV q8_0 + Native MTP
llama-server \
  -hf smolnikov/Ameli-9B-GGUF:Q4_K_M \
  --mmproj-hf smolnikov/Ameli-9B-GGUF \
  --ctx-size 16384 -fa on -ctk q8_0 -ctv q8_0 \
  --reasoning-format deepseek \
  --spec-type draft-mtp --spec-draft-n-max 3 \
  --temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 0.5
```

Для мгновенных ответов без длинного `<think>` добавьте `--reasoning-budget 0`.

## Лицензия и атрибуция

- Лицензия: `Apache-2.0` (см. [LICENSE](LICENSE) и [NOTICE](NOTICE)).

---

**Ameli** is a Russian-first multimodal agentic GGUF model family (`2B`, `4B`, `9B`, `27B`, `Apache-2.0`), optimized for smartphones, laptops, Apple Silicon, and desktop GPUs with compact `Q8_0` / `BF16` vision `mmproj` projectors, `Flash Attention + q8_0 KV`, and embedded Native MTP (`mtp.layers.0`, `15` tensors).
