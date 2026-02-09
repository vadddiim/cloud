# Лабораторная работа 2. Сравнение сервисов Amazon Web Services и Microsoft Azure. Создание единой кросс-провайдерной сервисной модели.

### Цель работы

Получение навыков аналитики и понимания спектра публичных облачных сервисов без привязки к вендору. Формирование у студентов комплексного видения Облака.

### Дано:

- Данные лабораторной работы 1.
- Слепок данных биллинга от провайдера после небольшой обработки в виде SQL-параметров. Символ % в начале/конце означает, что перед/после него может стоять любой набор символов.
- Образец итогового соответствия, что желательно получить в конце. В этом же документе

### Необходимо:

- Импортировать файл .csv в Excel или любую другую программу работы с таблицами. Для Excel делается на вкладке Данные – Из текстового / csv файла – выбрать файл, разделитель – точка с запятой.
- Распределить потребление сервисов по иерархии, чтобы можно было провести анализ от большего к меньшему (напр. От всех вычислительных ресурсов Compute дойти до конкретного типа использования - Выделенной стойка в датацентре Dedicated host usage). При этом сохранять логическую концепцию, выработанную в Лабораторной работе 1.
- Сохранить файл и залить в соответствующую папку на Google Drive.

### Алгоритм работы:

Сопоставить входящие данные от провайдера с его же документацией. Написать в соответствие колонкам справа значения 5 колонок слева, которые бы однозначно классифицировали тип сервиса. Для столбцов IT Tower и Service Family значения можно выбрать из образца. В ходе выполнения работы не отходить от принципов классификации, выбранных в Лабораторной работе 1. Например, если сервис Машинного обучения был разбит на Вычислительные мощности и Облачные сервисы, то продолжать его разбивать и в новых данных.

## Ход работы

Я выбрал опять **8 вариант**, потому что я использовал его в 1 лабораторной. После этого я импортировал csv в Excel. В файле нужно было заполнить пустые строчки IT Tower, Service Family, Service Type, Service Sub Type, Service Usage Type. Принцип тот же самый что и раньше - на основе биллинговый данных, узнаем какие сервисы Azure были использованы. Я воспользовался документацией по ссылке: [https://learn.microsoft.com/azure/](https://learn.microsoft.com/azure/).

После этого у меня получилась заполненная таблица:

![](screenshot.png)

## Классификация сервисов Azure

Storage:

- Azure Storage (Storage usage, Standard IO for Table/Queue)

Cloud Services/Compute:

- Virtual Machines (Compute hours)
- Virtual Machines - Licenses (License usage)
- Azure Container Instances (Container runtime duration)
- Azure Batch (Batch usage)

Cloud Services/AI & Machine Learning:

- Azure Machine Learning (ML service usage)
- Cognitive Services (Cognitive API transactions)

Cloud Services/Application Hosting:

- Azure App Service (Web Apps) (Compute hours, IP-based SSL, Free web sites)

Cloud Services/Application Integration:

- Service Bus (Standard IO usage)
- Event Grid (Operations: events, delivery attempts)
- Azure SignalR Service (Messages / connections)

Cloud Services/IoT:

- IoT Hub (IoT messaging)

Cloud Services/Media:

- Azure Media Services (Media processing and streaming)

Cloud Services/Business Continuity:

- Azure Site Recovery (VM replication to Azure)

Networking:

- Virtual Network (Virtual network usage)
- Load Balancer (Load balancer usage)
- Azure CDN (Data transfer)
- Bandwidth (Egress data transfer)

Security:

- Azure Active Directory B2C (Basic authentications)

Business Applications:

- Dynamics 365 Customer Insights (Daily unit: Standard S1)

DevOps:

- Visual Studio / Azure DevOps (Users, Hosted/Private agents, Telemetry/monitoring)

Marketplace:

- Azure Marketplace (Marketplace charges)

## Вывод

В ходе работы мы познакомились соблачными сервисами Azure, выполнили анализ строк биллинга.
