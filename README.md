# NextCore AI Eval — данные и скрипты к серии статей на Хабре

В этом репозитории собраны обезличенные сводки, таблицы проверок и фрагменты журналов, по которым можно самостоятельно перепроверить все расчёты из четырёх статей команды NextCore на Хабре.

Все CSV-файлы сохранены в кодировке `UTF-8 with BOM`, поэтому корректно открываются в Microsoft Excel на Windows (включая кириллицу) и в Google Таблицах.

## Структура

### 1. `01-qwen4/` — Qwen 4: режимы рассуждений (`off`, `low`, `high`, `xhigh`)
- `qwen4_modes_by_suite.csv` — результаты и расход выходных токенов по всем 28 наборам (544 проверки) во всех четырёх режимах.
- `qwen4_low_vs_xhigh_transitions.csv` — все 544 пары `low` vs `xhigh` (`414` общих зачётов, `91` общий отказ, `22` только `low`, `17` только `xhigh`, включая 4 обрыва `truncated` на `swe-bench`).
- `ruler_projects_json_check.json` — все 32 ответа по 8 вымышленным проектам RULER (включая `ruler_v3_budget_420_vektor`) с эталонами и результатами строгой проверки против `JSONDecoder.raw_decode`.
- `verify_raw_decode.py` — скрипт проверки: запустите `python verify_raw_decode.py` внутри папки `01-qwen4/`, чтобы воспроизвести `5/8 -> 8/8` (`off: 4/8`).

### 2. `02-dgx-spark/` — Нагрузочный тест NVIDIA DGX Spark
- `dgx_spark_server_config.json` — параметры стенда из `/props` (`llama.cpp` сборка `b13368-7b923e60a`, `total_slots: 2`, `n_ctx: 131072`, `Qwen4-35B-A3B-Uncensored-Q8_0.gguf`, `max_tokens: 256`, SLA `2 с / 15 с`).
- `dgx_spark_cells_summary.csv` — агрегированные метрики по 12 ячейкам (`short_500` и `long_8k` × `1, 2, 4, 8, 16, 32` клиентов).
- `dgx_spark_latency_samples.csv` — все 126 индивидуальных замеров задержек (`ttft_seconds`, `decode_seconds`, `total_seconds`, `output_tokens`, `sla_passed`).

### 3. `03-qwen-deepseek/` — Qwen 4 `low` против DeepSeek V4.1 Flash
- `qwen4_vs_deepseek_392_pairs.csv` — все 392 сопоставимые проверки с колонками `0/1` (`qwen4_low_passed`, `deepseek_passed`). Откройте файл в Excel, включите автофильтр и добавьте `=ПРОМЕЖУТОЧНЫЕ.ИТОГИ(9; D2:D393)` / `=SUBTOTAL(9, D2:D393)`:
  - снимите галочку с `quote-agent` → Qwen 4 выйдет вперёд (`287` против `284`);
  - верните `quote-agent` и снимите галочку с `swe-bench` → DeepSeek выиграет с отрывом в 11 баллов (`290` против `279`).
- `suite_filter_audit.csv` — полный аудит всех 28 наборов: число задач, зачёты Qwen 4 и DeepSeek до и после фильтрации (`436/544`, `389/484`, `375/472`, `377/472`, `296/392`, `298/392`, RULER `9/12` vs `12/12`), версии оценщика (`scorer_version`) и `suite_sha256`.

### 4. `04-russian-vs-chinese/` — Российские модели против китайских
- `common_18_suites_criteria.csv` — список 18 сопоставимых наборов с `suite_sha256`, версиями оценщика (`2.4.0` vs `2.3.0`) и лимитами `max_tokens`.
- `five_models_18_suites_summary.csv` — сводная таблица пяти моделей по 18 наборам + итоги `392`, `288` (без `no-context`/`oracle`), `52` (`BM25`) и `52` (`oracle`).
- `four_local_models_28_suites.csv` — полная матрица четырёх локальных моделей по 28 наборам (`544` проверки).
- `five_models_configs_and_cable_case.json` — параметры запуска всех пяти моделей и полные ответы/вызовы инструментов в задаче `agent.choose_cheapest` (заказ кабелей на 17,80 ₽).
