<div align="center">

# overTuretai

### AI-платформа слежения для Raspberry Pi

Автоматическое обнаружение людей и автомобилей с плавным управлением панорамой и наклоном камеры.

[![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%203-C51A4A?style=for-the-badge&logo=raspberrypi&logoColor=white)](https://www.raspberrypi.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Camera](https://img.shields.io/badge/Camera-720p-green?style=for-the-badge&logo=logitech&logoColor=white)](#)
[![License](https://img.shields.io/badge/License-TBD-orange?style=for-the-badge)](#)

[Быстрый старт](#быстрый-старт) · [Архитектура](#архитектура) · [Конфигурация](#конфигурация) · [Безопасность](#безопасность)

</div>

---

## О проекте

**overTuretai** превращает Raspberry Pi в интеллектуальную панорамную наблюдательную платформу.

Система получает поток с USB-камеры Logitech, анализирует кадр, выбирает цель и плавно перемещает камеру в ту же точку экрана.

> **Целевая задача:** надёжное обнаружение лиц и автомобилей при умеренном потреблении ресурсов Raspberry Pi 3.

## Возможности

<table>
<tr>
<td width="50%">

### Компьютерное зрение

- Обнаружение лиц
- Обнаружение автомобилей
- Выбор ближайшей или наиболее подходящей цели
- Поддержка дополнительных моделей

</td>
<td width="50%">

### Механическое управление

- Панорамирование по оси X
- Наклон по оси Y
- Плавное пропорциональное управление
- Ограничение углов и dead zone

</td>
</tr>
<tr>
<td>

### Надёжность

- Автостоп при потере кадра
- Безопасная остановка при завершении
- Ограничение скорости перемещения
- Конфигурация через YAML

</td>
<td>

### Разработка

- Режим `dry-run`
- Абстракция сервоприводов
- Модульное тестирование
- Совместимость с Python 3.9+

</td>
</tr>
</table>

## Архитектура

```mermaid
flowchart LR
    CAM["Logitech 720p USB"] --> CV["OpenCV + AI Detection"]
    CV --> TC["Target Selector"]
    TC --> CTRL["Tracking Controller"]
    CTRL --> PCA["PCA9685 PWM"]
    PCA --> PAN["Pan Servo"]
    PCA --> TILT["Tilt Servo"]

    style CAM fill:#111827,stroke:#38bdf8,color:#fff
    style CV fill:#111827,stroke:#a78bfa,color:#fff
    style TC fill:#111827,stroke:#34d399,color:#fff
    style CTRL fill:#111827,stroke:#fb7185,color:#fff
    style PCA fill:#111827,stroke:#fbbf24,color:#fff
```

```text
Камера ──> Детекция ──> Расчёт смещения ──> Ограничение углов ──> PCA9685
  │                                     │
  │                                     └──> Панорама + наклон
  └──> Потеря кадра ──> emergency stop
```

## Аппаратная платформа

| Компонент | Параметр |
|---|---|
| SBC | Raspberry Pi 3 |
| ОС | Raspberry Pi OS Lite 32-bit |
| Камера | Logitech USB Camera, 720p |
| Контроллер PWM | Adafruit PCA9685 |
| Интерфейс | I2C, адрес `0x40` |
| Приводы | 2 стандартных сервопривода |
| Частота PWM | `50 Гц` |

## Быстрый старт

### 1. Подготовить Raspberry Pi

```bash
sudo apt update
sudo apt install -y python3-pip python3-opencv i2c-tools
sudo raspi-config
```

Включите **Interface Options → I2C**.

### 2. Проверить PCA9685

```bash
sudo i2cdetect -y 1
```

Ожидаемый адрес контроллера: `0x40`.

### 3. Установить проект

```bash
git clone https://github.com/u2kdev/overturetai.git
cd overturetai
python3 -m pip install -e .
python3 -m pip install adafruit-circuitpython-pca9685 adafruit-circuitpython-servokit
```

### 4. Запустить тестовый режим

```bash
python3 -m overturetai.app --dry-run
```

Тестовый режим не отправляет команды на аппаратные сервоприводы.

### 5. Запустить приложение

```bash
python3 -m overturetai.app --config config/default.yaml
```

## Конфигурация

Основные параметры находятся в [`config/default.yaml`](config/default.yaml):

```yaml
camera:
  device: 0
  width: 640
  height: 480
  fps: 15

tracking:
  pan_channel: 0
  tilt_channel: 1
  pan_range: [30, 150]
  tilt_range: [30, 150]
  pan_gain: 0.12
  tilt_gain: 0.12
  dead_zone: 10
  max_step: 5
```

### Рекомендуемый стартовый профиль

| Параметр | Значение |
|---|---:|
| Разрешение | `640×480` |
| Частота кадров | до `15 FPS` |
| Диапазон панорамы | `30°–150°` |
| Диапазон наклона | `30°–150°` |
| Шаг движения | максимум `5°` |
| Мёртвая зона | `10 px` |

## Запуск тестов

```bash
python3 -m pip install pytest
python3 -m pytest -q
```

```text
3 passed
```

## Безопасность

- Не устанавливайте систему в режим управления вооружёнными объектами.
- Отключите питание сервоприводов перед механической настройкой.
- Не позволяйте сервоприводам достигать их механических упоров.
- Всегда устанавливайте угловые ограничения программно.
- Используйте отдельный источник питания для сервоприводов.
- Общий провод питания и сигнала должен быть надёжно соединён с PCA9685 и Raspberry Pi.

При потере кадра или программной ошибке система переводится в безопасный стоп-состояние.

## Roadmap

- [ ] Добавить детектор лиц и автомобилей
- [ ] Реализовать выбор цели с приоритетом
- [ ] Оптимизировать обработку под Pi 3
- [ ] Добавить web-интерфейс с live preview
- [ ] Добавить журнал событий
- [ ] Добавить systemd-сервис для автозапуска
- [ ] Добавить профили для нескольких разрешений камеры
- [ ] Добавить CI-тестирование

## Структура проекта

```text
overTuretai/
├── config/
│   └── default.yaml
├── docs/
│   └── superpowers/specs/
├── src/
│   └── overturetai/
│       ├── app.py
│       ├── servo.py
│       └── tracking.py
├── tests/
│   └── test_tracking.py
├── pyproject.toml
└── README.md
```

## Контроль качества

- Модульная проверка ограничения углов
- Проверка направления движения к цели
- Проверка dead zone
- Проверка dry-run без реального I2C
- Безопасный тестовый режим сервоприводов

## Дизайн и документация

Архитектурный документ:

[`docs/superpowers/specs/2027-01-01-overturetai-design.md`](docs/superpowers/specs/2027-01-01-overturetai-design.md)

---

<div align="center">

**overTuretai** · Raspberry Pi · Python · Computer Vision · OpenCV

</div>
