# Ameli (`v0.6-flagship` / `9B v0.7-balanced`)

**Ameli** - линейка мультимодальных агентных моделей с приоритетом русского языка, адаптированная для локального запуска на сервере или ноутбуке пользователя (включая [CapyAgent](https://github.com/smolnikov-k)) с поддержкой инструментов, изображений (`mmproj`) и встроенным Native MTP (`mtp.layers.0`, `--spec-type draft-mtp`).

Разработка: Kirill Smolnikov / CapyAgent. Сайт: https://smolnikovresearch.ru/models/ameli/

Связанные модели: [Кивок](https://huggingface.co/smolnikov/kivok-0.3b) и [Мигом](https://huggingface.co/smolnikov/migom-2b) - модели быстрых решений.

## Модели на Hugging Face

- Хаб линейки: https://huggingface.co/smolnikov/ameli
- **Ameli-27B (`v0.6-flagship`):** https://huggingface.co/smolnikov/Ameli-27B-GGUF (`Q4_K_M`, `Agent80 78/80 = 97.5%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-9B (`v0.7-balanced`):** https://huggingface.co/smolnikov/Ameli-9B-GGUF (`Q4_K_M`, `Agent80 76/80 = 95.0%`, `Identity 20/20`, `Vision 5/5`, `MTP 5/5`, Two-Stage Length-Aware RL)
- **Ameli-4B (`v0.6-flagship`):** https://huggingface.co/smolnikov/Ameli-4B-GGUF (`Q4_K_M`, `Agent80 75/80 = 93.8%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-2B (`v0.6-flagship`):** https://huggingface.co/smolnikov/Ameli-2B-GGUF (`Q8_0`, `Agent80 66/80 = 82.5%`, `Identity 20/20`, `Vision 5/5`)

## Публичные бенчмарки (`v0.6-flagship`, `temperature=0.0`, полные официальные сплиты)

Все 4 модели линейки `Ameli v0.6-flagship` проверены в детерминированном режиме (`temperature=0.0`, `--reasoning-format deepseek`, `max_tokens=4096`) на 7 признанных открытых сьютах (`lm-eval==0.4.13`, `evalplus==0.3.1`, `math-verify==0.9.0`, `bfcl-eval`). Полные результаты: [benchmarks_public_summary.json](benchmarks/v0.6-flagship/benchmarks_public_summary.json). Расширенный 9-сьютовый прогон `Ameli-9B v0.7-balanced` (`IFBench`, `LiveCodeBench v6` + 7 базовых сьютов) сейчас завершается и будет добавлен в `benchmarks/`.

| Модель (квант) | IFEval (P-Strict / I-Strict) | HumanEval / HE+ | MBPP / MBPP+ | GSM8K | MATH-500 | MGSM-ru | BFCL v3 Non-Live (Macro / Micro) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Ameli-27B** (`Q4_K_M`) | `78.37%` / `78.66%` | `81.1%` / `75.6%` | `75.4%` / `64.0%` | `92.57%` | `71.6%` | `88.00%` | `78.18%` / `80.56%` |
| **Ameli-9B** (`Q4_K_M`, `v0.6`) | `71.72%` / `76.38%` | `91.5%` / `89.0%` | `88.6%` / `73.8%` | `93.33%` | `71.2%` | `80.00%` | `67.32%` / `71.61%` |
| **Ameli-4B** (`Q4_K_M`) | `61.18%` / `70.02%` | `79.3%` / `75.0%` | `66.9%` / `56.1%` | `86.13%` | `49.6%` | `71.20%` | `80.45%` / `81.69%` |
| **Ameli-2B** (`Q8_0`) | `48.43%` / `58.15%` | `40.9%` / `38.4%` | `38.6%` / `34.7%` | `67.32%` | `39.6%` | `47.60%` | `78.12%` / `79.68%` |

## Быстрый старт (`llama-server`)

```bash
llama-server \
  -hf smolnikov/Ameli-9B-GGUF:Q4_K_M \
  --mmproj-hf smolnikov/Ameli-9B-GGUF \
  --ctx-size 16384 \
  --reasoning-format deepseek \
  --spec-type draft-mtp --spec-draft-n-max 3 \
  --temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 0.5
```

## Лицензия и атрибуция

- Лицензия: `Apache-2.0` (см. [LICENSE](LICENSE) и [NOTICE](NOTICE)).

---

**Ameli** is a Russian-first multimodal agentic GGUF model family (`2B`, `4B`, `9B`, `27B`) (`Apache-2.0`), shipped with `BF16` vision `mmproj` projectors and embedded Native MTP (`mtp.layers.0`, `15` tensors) for local execution. `Ameli-9B` has been updated to **`v0.7-balanced`** (`Agent80 76/80 = 95.0%`).
