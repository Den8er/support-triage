# Маршрутизация заявок

[English](README.md) · [Русский](README.ru.md) · [Открыть демо](https://den8er.github.io/support-triage/?lang=ru)

Локальная классификация заявок на русском и английском. Сравните модель с поиском по словам и изучите спорные решения.

[![Маршрутизация заявок](docs/preview-ru.png)](https://den8er.github.io/support-triage/?lang=ru)

## Оценить классификатор

Из корня репозитория, Python 3.11. Создайте окружение командой `python -m venv .venv`. Активация в PowerShell — `.\.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python triage.py
python -m pytest -q
```

Попробуйте `python triage.py "Пришлите счёт за заказ"`. [Оценка с метриками по классам](docs/evaluation.json).

## Как устроен проект

В `data/train.csv` 48 синтетических заявок, в `data/test.csv` ещё 18 для проверки. `triage.py` использует символьный TF-IDF и логистическую регрессию. Точность первого класса считается до передачи оператору. Доля автоматизации учитывает порог оценки 0,50. Порог демонстрационный, выборка слишком мала для оценки качества в эксплуатации.

В папке `docs/` находится статическая демонстрация на примерах. Для обработки собственных данных используйте Python-команду выше.

Denis Matskov · Специалист по Data Science и AI-тренер · [Портфолио](https://den8er.github.io/Den8er/?lang=ru)
