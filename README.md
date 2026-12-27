<div align="center">

<img src="assets/banner.svg" width="100%" alt="ElianProtocol — KERNVIK, Cybersecurity, Blue Team, Linux and Networks">

[![Focus](https://img.shields.io/badge/Focus-Blue%20Team%20%2F%20SOC-24c79b?style=flat-square&labelColor=132631)](#направление)
[![Portfolio](https://img.shields.io/badge/Portfolio-Engineering-58a6ff?style=flat-square&labelColor=132631)](#проекты)
[![KERNVIK](https://img.shields.io/badge/KERNVIK-Projects-f0bc58?style=flat-square&labelColor=132631)](https://github.com/kernvik)

[Направление](#направление) · [Проекты](#проекты) · [Технологии](#технологии) · [Активность](#активность)

</div>

## Направление

Студент 4-го курса технического вуза, кафедра кибербезопасности информационных систем. Получаю опыт работы в банковском мониторинге и развиваюсь в технической информационной безопасности.

**Цель:** стажировка или junior-позиция в SOC / Blue Team, мониторинге событий ИБ и реагировании на инциденты.

- **Практика:** домашняя лаборатория Linux, сети, мониторинг инфраструктуры и автоматизация.
- **KERNVIK:** собственные инженерные проекты с документацией, тестированием и исследованием отказов.
- **ВКР:** исследование событий журнала регистрации 1С, выявление потенциальных инцидентов и обоснование их критичности (в процессе).

## Проекты

> [!NOTE]
> **Актуальный релиз · KERNVIK Security Academy 6.0.1**
>
> 448 учебных схем · 20 практических руководств · 12 визуальных тренажёров · 384 автоматические проверки релиза.
>
> [Открытая оболочка PWA](https://github.com/ElianProtocol/kernvik-academy-web)

### 01 · [KERNVIK Homelab](https://github.com/kernvik/kernvik-homelab)

Документированная домашняя лаборатория системного администрирования: Debian, Docker, SSH, Nginx, диагностика отказов, сохранение данных контейнеров, эксперименты с метриками и резервными копиями. Подтверждённые результаты и ограничения описаны в репозитории.

`Linux` `Docker Compose` `Nginx` `Git`

### 02 · [KERNVIK MonitorBox](https://github.com/kernvik/kernvik-monitoring)

Лабораторная сборка мониторинга на базе Uptime Kuma. Проверены обнаружение недоступности тестового сервиса и восстановление. [Foundation v0.1.0](https://github.com/kernvik/kernvik-monitoring/releases/tag/v0.1.0).

`Docker` `HTTP` `Uptime Kuma`

### 03 · [KERNVIK Security Academy](https://github.com/ElianProtocol/kernvik-academy-web)

Персональная учебная платформа по ИБ и системному администрированию: теория, практика, карта знаний, видеотека и прогресс; авторизация, синхронизация между устройствами и зашифрованная офлайн-копия. Версия 6.0.1 завершила этап основной разработки и прошла автоматические проверки релиза. Учебные материалы защищены входом в аккаунт.

`JavaScript` `Supabase` `PostgreSQL` `PWA`

### Утилиты и автоматизация

- [**network-pinger**](https://github.com/ElianProtocol/network-pinger) — HTTP-проверки с различием сетевой доступности и статуса, таймаутом и JSONL-журналом. [![Go CI](https://github.com/ElianProtocol/network-pinger/actions/workflows/ci.yml/badge.svg)](https://github.com/ElianProtocol/network-pinger/actions/workflows/ci.yml)
- [**linux-log-rotator**](https://github.com/ElianProtocol/linux-log-rotator) — учебная ротация журналов остановленного приложения с сохранением уникальных архивов. [![Go CI](https://github.com/ElianProtocol/linux-log-rotator/actions/workflows/ci.yml/badge.svg)](https://github.com/ElianProtocol/linux-log-rotator/actions/workflows/ci.yml)

<details>
<summary><b>Другие разработки KERNVIK</b></summary>

| Проект | Назначение | Состояние |
| :--- | :--- | :--- |
| Platform | Каталог инженерных решений и конфигуратор инфраструктуры Architect | Локальный прототип |
| MonitorBox Console | Панель интеграции и визуализации метрик | Разработка |
| Marketplace Manager | Локальная CRM для заказов и аналитики | Кандидат в релиз |
| SaveManager | Архивирование, SHA-256 и восстановление сохранений Windows | Кандидат в релиз |

</details>

Открытая часть портфолио доступна в [организации KERNVIK](https://github.com/kernvik). Закрытый код, личные данные и текущие закрытые учебные материалы не входят в публичные сборки.

Обе Go-утилиты проверены на локальных синтетических данных: тесты, `go vet` и сборка. Не заявляю их готовность к промышленной эксплуатации.

## Технологии

<img src="assets/stack.svg" width="100%" alt="Go, Linux, Git, Docker — практическое знакомство; Python, Networks и SOC/SIEM — в процессе изучения">

| Использую в личных и учебных проектах | Углубляю знания |
| :--- | :--- |
| Go, Linux, Git, Docker / Compose | TCP/IP, DNS, HTTP/TLS, Wireshark |
| JavaScript, HTML, CSS, Python, SQLite | Windows, Active Directory, журналы событий |
| Supabase, PostgreSQL, GitHub Actions | SOC, SIEM, анализ алертов и расследования |

Коммерческий опыт в технической ИБ ещё предстоит получить. Практические результаты отражены в документации проектов.

## План развития

- [x] Учебные утилиты на Go
- [x] Домашняя лаборатория и базовый мониторинг сервисов
- [x] Учебная платформа KERNVIK Security Academy
- [ ] Сетевой анализ и углубление TCP/IP
- [ ] Linux, Windows и анализ журналов событий
- [ ] Учебная SIEM и отчёты по расследованиям
- [ ] Правила обнаружения инцидентов в журнале 1С для ВКР

## Активность

<img src="assets/activity.svg?v=2" width="100%" alt="Animated GitHub contribution activity and statistics">

<details>
<summary>Как устроена эта визуализация</summary>

График формируется из календаря доступных GitHub Contributions. Червячок проходит по календарю, клетки гаснут при касании и восстанавливаются. SVG обновляется через GitHub Actions при доступном API. Статистика отражает активность GitHub, а не уровень квалификации.

</details>

<div align="center">

[Все репозитории](https://github.com/ElianProtocol?tab=repositories) · [KERNVIK](https://github.com/kernvik)

</div>
