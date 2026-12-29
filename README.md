# NextCore AI Eval — данные и скрипты к серии статей на Хабре

<p>
  <a href="https://next-core.ru/"><img src="https://img.shields.io/badge/Сайт-next--core.ru-10e89c?style=for-the-badge&logo=googlechrome&logoColor=0d1117" alt="NextCore Website"></a>
  <a href="https://t.me/NextCoreConsulting"><img src="https://img.shields.io/badge/Telegram-@NextCoreConsulting-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="NextCore Telegram"></a>
  <img src="https://img.shields.io/badge/NextCore%20AI%20Eval-4%20статьи%20%7C%20544%20проверки-6e40c9?style=for-the-badge" alt="NextCore AI Eval">
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Hardware-NVIDIA%20DGX%20Spark-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA DGX Spark">
  <img src="https://img.shields.io/badge/Inference-llama.cpp%20(GGUF%20Q8__0)-24292f?style=flat-square" alt="llama.cpp GGUF Q8_0">
  <img src="https://img.shields.io/badge/Models-Qwen%204%20%7C%20DeepSeek%20%7C%20GigaChat%204%20%7C%20T--Pro%20%7C%20T--Lite-0f766e?style=flat-square" alt="Tested Models">
  <img src="https://img.shields.io/badge/Data-CSV%20(UTF--8%20BOM)%20%7C%20JSON-4b5563?style=flat-square" alt="Data Format">
</p>

В этом репозитории собраны обезличенные сводки, таблицы проверок и фрагменты журналов, по которым можно самостоятельно перепроверить все расчёты из четырёх статей команды [NextCore](https://next-core.ru/) на Хабре.

Все CSV-файлы сохранены в кодировке `UTF-8 with BOM`, поэтому корректно открываются в Microsoft Excel на Windows (включая кириллицу) и в Google Таблицах.

## Структура

### 1. [`01-qwen4/`](01-qwen4/) — Qwen 4: режимы рассуждений (`off`, `low`, `high`, `xhigh`)
- [`qwen4_modes_by_suite.csv`](01-qwen4/qwen4_modes_by_suite.csv) — результаты и расход выходных токенов по всем 28 наборам (544 проверки) во всех четырёх режимах.
- [`qwen4_low_vs_xhigh_transitions.csv`](01-qwen4/qwen4_low_vs_xhigh_transitions.csv) — все 544 пары `low` vs `xhigh` (`414` общих зачётов, `91` общий отказ, `22` только `low`, `17` только `xhigh`, включая 4 обрыва `truncated` на `swe-bench`).
- [`ruler_projects_json_check.json`](01-qwen4/ruler_projects_json_check.json) — все 32 ответа по 8 вымышленным проектам RULER (включая `ruler_v3_budget_420_vektor`) с эталонами и результатами строгой проверки против `JSONDecoder.raw_decode`.
- [`verify_raw_decode.py`](01-qwen4/verify_raw_decode.py) — скрипт проверки: запустите `python verify_raw_decode.py` внутри папки `01-qwen4/`, чтобы воспроизвести `5/8 -> 8/8` (`off: 4/8`).

### 2. [`02-dgx-spark/`](02-dgx-spark/) — Нагрузочный тест NVIDIA DGX Spark
- [`dgx_spark_server_config.json`](02-dgx-spark/dgx_spark_server_config.json) — параметры стенда из `/props` (`llama.cpp` сборка `b13368-7b923e60a`, `total_slots: 2`, `n_ctx: 131072`, [`Qwen4-35B-A3B-Uncensored-Q8_0.gguf`](https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q8_0-GGUF), `max_tokens: 256`, SLA `2 с / 15 с`).
- [`dgx_spark_cells_summary.csv`](02-dgx-spark/dgx_spark_cells_summary.csv) — агрегированные метрики по 12 ячейкам (`short_500` и `long_8k` × `1, 2, 4, 8, 16, 32` клиентов).
- [`dgx_spark_latency_samples.csv`](02-dgx-spark/dgx_spark_latency_samples.csv) — все 126 индивидуальных замеров задержек (`ttft_seconds`, `decode_seconds`, `total_seconds`, `output_tokens`, `sla_passed`).

### 3. [`03-qwen-deepseek/`](03-qwen-deepseek/) — Qwen 4 `low` против DeepSeek V4.1 Flash
- [`qwen4_vs_deepseek_392_pairs.csv`](03-qwen-deepseek/qwen4_vs_deepseek_392_pairs.csv) — все 392 сопоставимые проверки с колонками `0/1` (`qwen4_low_passed`, `deepseek_passed`). Откройте файл в Excel, включите автофильтр и добавьте `=ПРОМЕЖУТОЧНЫЕ.ИТОГИ(9; D2:D393)` / `=SUBTOTAL(9, D2:D393)`:
  - снимите галочку с `quote-agent` → Qwen 4 выйдет вперёд (`287` против `284`);
  - верните `quote-agent` и снимите галочку с `swe-bench` → DeepSeek выиграет с отрывом в 11 баллов (`290` против `279`).
- [`suite_filter_audit.csv`](03-qwen-deepseek/suite_filter_audit.csv) — полный аудит всех 28 наборов: число задач, зачёты Qwen 4 и DeepSeek до и после фильтрации (`436/544`, `389/484`, `375/472`, `377/472`, `296/392`, `298/392`, RULER `9/12` vs `12/12`), версии оценщика (`scorer_version`) и `suite_sha256`.

### 4. [`04-russian-vs-chinese/`](04-russian-vs-chinese/) — Российские модели против китайских (локальный стенд DGX Spark)
- [`four_local_models_28_suites.csv`](04-russian-vs-chinese/four_local_models_28_suites.csv) — полная матрица четырёх локальных моделей (`Qwen 4 low`, `GigaChat 4`, `T-Pro 2.1`, `T-Lite 2.1`) по всем 28 наборам (`544` проверки).
- [`four_local_models_perf_and_tokens.csv`](04-russian-vs-chinese/four_local_models_perf_and_tokens.csv) — скорость генерации на NVIDIA DGX Spark (`c=1, 2, 4, 8`), SLA (`2 с / 15 с`), медианный TTFT, расход выходных токенов, время прогона 544 проверок, число обрывов `truncated` и ошибок `http_400`, параметры `size_gb`, `n_ctx` и сборки `llama.cpp`.
- [`five_models_configs_and_cable_case.json`](04-russian-vs-chinese/five_models_configs_and_cable_case.json) — параметры запуска и полные ответы/вызовы инструментов в задаче `agent.choose_cheapest` (заказ кабелей на 17,80 ₽).
- [`common_18_suites_criteria.csv`](04-russian-vs-chinese/common_18_suites_criteria.csv) и [`five_models_18_suites_summary.csv`](04-russian-vs-chinese/five_models_18_suites_summary.csv) — архивные таблицы из v1 со стыковкой 18 общих наборов с облачной DeepSeek V4.1 Flash (`392` проверки).

## Быстрая проверка локально

```bash
git clone https://github.com/HolSoul/nextcore-benchmarks.git
cd nextcore-benchmarks/01-qwen4
python verify_raw_decode.py
```

## О команде NextCore

Команда [NextCore](https://next-core.ru/) разрабатывает ПО под ключ, B2B SaaS, корпоративные ИИ-системы в закрытом контуре и другие заказные продукты, а также поддерживает внутренний стенд **[NextCore](https://next-core.ru/) AI Eval** для воспроизводимого тестирования локальных и облачных LLM.

- Сайт: [next-core.ru](https://next-core.ru/)
- Telegram: [@NextCoreConsulting](https://t.me/NextCoreConsulting)
