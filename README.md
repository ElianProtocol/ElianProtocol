<img src="assets/banner.svg" width="100%" alt="ElianProtocol — Junior System Administrator. Linux, Docker, сети и мониторинг.">

**Ищу работу младшим системным администратором.** Мне интересны поддержка рабочих мест, администрирование Linux и диагностика локальных сетей.

Учусь на 4-м курсе по профилю «Кибербезопасность информационных систем». Работаю в группе мониторинга контактного центра банка. Дома настраиваю Linux-сервисы и воспроизвожу типичные сбои. В [KERNVIK](https://github.com/kernvik) публикую конфигурации, инструкции и результаты проверок.

## Домашняя лаборатория

[**KERNVIK Homelab**](https://github.com/kernvik/kernvik-homelab) объединяет восемь лабораторных работ. Для них я развернул Debian 13 в VirtualBox, установил Docker Engine и настроил доступ к GitHub по SSH.

Для [**KERNVIK MonitorBox**](https://github.com/kernvik/kernvik-monitoring) подготовил конфигурацию Docker Compose с Uptime Kuma. В той же сети Docker запустил Nginx и настроил проверку его доступности по HTTP каждые 20 секунд.

<a href="https://github.com/kernvik/kernvik-homelab/blob/main/docs/ARCHITECTURE.md"><img src="assets/stack.svg" width="100%" alt="Схема стенда. Uptime Kuma проверяет Nginx по HTTP каждые 20 секунд и хранит историю в томе Docker."></a>

### Что проверил на стенде

- [**Отказ Nginx**](https://github.com/kernvik/kernvik-homelab/tree/main/05-incident). Остановил тестовый контейнер и дождался статуса `DOWN`. После запуска проверил, что статус вернулся к `UP` и оба события появились в истории.
- [**Сохранность данных Docker**](https://github.com/kernvik/kernvik-homelab/tree/main/06-persistence). Пересоздал контейнер Uptime Kuma с тем же томом. Настройки, графики и история сбоя сохранились.
- [**Восстановление SQLite**](https://github.com/kernvik/kernvik-homelab/tree/main/08-backup). Восстановил отдельную базу метрик из локальной копии. Сверил число записей с исходной базой и проверил права на восстановленный файл.

## Инструменты и навыки

| Направление | Что делаю |
| --- | --- |
| Linux | В Debian устанавливаю пакеты через APT, управляю службами через systemd, проверяю права и читаю журналы. В Astra Linux работаю как пользователь. |
| Сети | Проверяю доступность узлов и маршруты через `ping` и `traceroute`. Изучаю TCP/IP, DNS, DHCP, NAT и VLAN. |
| Windows | Устанавливаю ОС, проверяю загрузку ПК и оперативную память. Изучаю Active Directory и групповые политики. |
| Автоматизация | Использую Bash, пишу учебные утилиты на Go, храню конфигурации в Git и запускаю проверки через GitHub Actions. |

## Утилиты и проекты

- [**Network Pinger**](https://github.com/ElianProtocol/network-pinger) проверяет HTTP-сервисы, различает тайм-аут и ответ с кодом ошибки, записывает результаты в журнал JSONL.
- [**Linux Log Rotator**](https://github.com/ElianProtocol/linux-log-rotator) создаёт архив журнала остановленного приложения и подготавливает пустой файл для следующего запуска. При совпадении имён сохраняет оба архива.
- [**KERNVIK Security Academy**](https://github.com/ElianProtocol/kernvik-academy-web) — моя учебная платформа по системному администрированию и ИБ. В открытом репозитории есть клиентская часть, тесты и история релизов. На планшете можно заниматься офлайн.

<details>
<summary><b>Другие разработки KERNVIK</b></summary>

| Проект | Назначение | Состояние |
| :--- | :--- | :--- |
| Platform | Каталог инженерных решений и конфигуратор инфраструктуры Architect | Локальный прототип |
| MonitorBox Console | Панель интеграции и визуализации метрик | Разработка |
| Marketplace Manager | Локальная CRM для заказов и аналитики | Кандидат в релиз |
| SaveManager | Архивирование, SHA-256 и восстановление сохранений Windows | Кандидат в релиз |

</details>

## Что изучаю дальше

- Планирую настроить домен Active Directory на Windows Server, подключить клиентский ПК и проверить применение групповых политик.
- На Debian хочу проверить запуск резервного копирования по расписанию и восстановление с отдельного носителя.
- Для выпускной работы изучаю журнал регистрации 1С и способы оценивать критичность событий.

## Активность

<img src="assets/activity.svg?v=2" width="100%" alt="Анимированный календарь активности ElianProtocol на GitHub">

<details>
<summary>Как устроена эта визуализация</summary>

GitHub Actions строит SVG по календарю активности. Червячок проходит по клеткам, которые гаснут при касании и постепенно загораются снова.

</details>

<div align="center">

[Все репозитории](https://github.com/ElianProtocol?tab=repositories) &nbsp; [KERNVIK](https://github.com/kernvik)

</div>
