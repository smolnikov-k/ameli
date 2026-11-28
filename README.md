# Ameli (`v0.6-flagship`)

**Ameli** - линейка мультимодальных агентных моделей с приоритетом русского языка, адаптированная для локального запуска на сервере пользователя (включая [CapyAgent](https://github.com/smolnikov-k)) с поддержкой инструментов, изображений (`mmproj`) и встроенным Native MTP (`mtp.layers.0`, `--spec-type draft-mtp`).

Разработка: Kirill Smolnikov / CapyAgent.

Связанные модели: [Кивок](https://huggingface.co/smolnikov/kivok-0.3b) и [Мигом](https://huggingface.co/smolnikov/migom-2b) - модели быстрых решений.

## Модели на Hugging Face

- Хаб линейки: https://huggingface.co/smolnikov/ameli
- **Ameli-27B:** https://huggingface.co/smolnikov/Ameli-27B-GGUF (`Q4_K_M`, `Agent80 78/80 = 97.5%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-9B:** https://huggingface.co/smolnikov/Ameli-9B-GGUF (`Q4_K_M`, `Agent80 75/80 = 93.8%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-4B:** https://huggingface.co/smolnikov/Ameli-4B-GGUF (`Q4_K_M`, `Agent80 75/80 = 93.8%`, `Identity 20/20`, `Vision 5/5`)
- **Ameli-2B:** https://huggingface.co/smolnikov/Ameli-2B-GGUF (`Q8_0`, `Agent80 66/80 = 82.5%`, `Identity 20/20`, `Vision 5/5`)

## Быстрый старт (`llama-server`)

```bash
llama-server \
  -hf smolnikov/Ameli-4B-GGUF:Q4_K_M \
  --mmproj-hf smolnikov/Ameli-4B-GGUF \
  --ctx-size 16384 \
  --reasoning-format deepseek \
  --spec-type draft-mtp --spec-draft-n-max 3 \
  --temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 0.5
```

## Лицензия и атрибуция

- Лицензия: `Apache-2.0` (см. [LICENSE](LICENSE) и [NOTICE](NOTICE)).
- Базовые модели: `Qwen/Qwen3.5-{2B,4B,9B,27B}` (`Apache-2.0`).

---

**Ameli** is a Russian-first multimodal agentic GGUF model family (`2B`, `4B`, `9B`, `27B`) based on `Qwen/Qwen3.5` (`Apache-2.0`), shipped with `BF16` vision `mmproj` projectors and embedded Native MTP (`mtp.layers.0`, `15` tensors) for local execution.
