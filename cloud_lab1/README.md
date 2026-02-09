# Лабораторная работа 1. Знакомство с IaaS, PaaS, SaaS сервисами в облаке на примере Amazon Web Services (AWS). Создание сервисной модели.

### Цель работы

Знакомство с облачными сервисами. Понимание уровней абстракции над инфраструктурой в облаке. Формирование понимания типов потребления сервисов в сервисной-модели.

### Дано:

- Слепок данных биллинга от провайдера после небольшой обработки в виде SQL-параметров. Символ % в начале/конце означает, что перед/после него может стоять любой набор символов.
- Образец итогового соответствия, что желательно получить в конце. В этом же документе

### Необходимо:

- Импортировать файл .csv в Excel или любую другую программу работы с таблицами. Для Excel делается на вкладке Данные – Из текстового / csv файла – выбрать файл, разделитель – точка с запятой.
- Распределить потребление сервисов по иерархии, чтобы можно было провести анализ от большего к меньшему (напр. От всех вычислительных ресурсов Compute дойти до конкретного типа использования - Выделенной стойка в датацентре Dedicated host usage).
- Сохранить файл и залить в соответствующую папку на Google Drive.

### Алгоритм работы:

Сопоставить входящие данные от провайдера с его же документацией. Написать в соответствие колонкам справа значения 5 колонок слева, которые бы однозначно классифицировали тип сервиса. Для столбцов IT Tower и Service Family значения можно выбрать из образца.

## Ход работы

Я выбрал **8 вариант**. После этого я импортировал csv в Excel. В файле нужно было заполнить пустые строчки IT Tower, Service Family, Service Type, Service Sub Type, Service Usage Type. Для этого я воспользовался гуглом, использовал файл-пример и заглянул в документацию AWS: [https://docs.aws.amazon.com/](https://docs.aws.amazon.com/).

После чего у меня получилась заполненная таблица:

![](screenshot.png)

## Классификация сервисов из файла

Storage:

- Amazon FSx (ThroughputCapacity, Storage, BackupUsage, DataTransfer-Regional-Bytes)
- Amazon S3 Glacier (Storage/TimedStorage, Requests Tier1–3, Provisioned Capacity, EarlyDelete)

Cloud Services/Analytics:

- Amazon SageMaker (Studio, Training, Processing, Batch Transform, Inference, Ground Truth)
- Amazon DynamoDB (Read/Write Capacity: Provisioned + On-Demand, Backup & Restore, Streams)
- Amazon DynamoDB Accelerator (DAX) (NodeUsage)

Cloud Services/Application Integration:

- Amazon EKS (Standard EKS, Fargate vCPU-Hours, Fargate GB-Hours)
- AWS Amplify (BuildDuration, DataTransferOut)

Security:

- Amazon GuardDuty (EventsAnalyzed)
- Amazon Inspector (Agent/Network Assessments)

DevOps:

- AWS Backup (Warm/Cold Storage, Restore, EarlyDelete)

## Вывод

В ходе работы мы познакомились соблачными сервисами AWS, выполнили анализ строк биллинга.
