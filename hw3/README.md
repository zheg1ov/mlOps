# Домашняя работа 3 — Git LFS и DVC

Цель работы — разделить версионирование кода и больших данных, описать воспроизводимый DVC-пайплайн и показать, какие стадии пересчитываются при изменении параметров.

## Что реализовано

- правило Git LFS для бинарных моделей `*.bin`;
- DVC sub-repository с безопасным локальным remote по умолчанию;
- четыре стадии: `prepare → split → train → evaluate`;
- параметры фильтрации и разбиения в `params.json`;
- метрика MAE в `metrics.json`;
- unit-тесты чистых Python-функций;
- альтернативная конфигурация S3-compatible remote без хранения credentials.

Это законченный учебный пример. В материалах занятия формальное задание на сдачу не было объявлено: преподаватель отправил вопрос к автору курса. Поэтому критерием готовности здесь считается воспроизводимый пайплайн, восстановление исходных данных через DVC и сравнение параметров/метрик между Git-ревизиями.

## Структура

```text
hw3/
├── .dvc/config          # локальный remote ../.dvc-storage
├── .gitattributes       # Git LFS для *.bin
├── dvc.yaml             # граф стадий
├── params.json          # параметры эксперимента
├── src/                 # генерация данных и стадии
└── tests/               # быстрые unit-тесты
```

Результаты стадий и исходный `data/raw.csv` исключены из Git. Код генерации создаёт 1000 целых чисел, поэтому исходник можно восстановить без скачивания внешнего датасета. После `dvc add` источником истины становится DVC metadata `data/raw.csv.dvc`.

## Подготовка

Команды рассчитаны на запуск из `hw3` в Bash/WSL. DVC можно установить отдельным инструментом, не загрязняя зависимости приложения:

```bash
uv tool install "dvc[s3]==3.67.1"
dvc doctor
git lfs version
```

В Windows PowerShell команды Python и DVC те же, но примеры с `export`, `unset` и `dd` нужно выполнять в WSL/Git Bash.

## Первый запуск с локальным remote

```bash
cd hw3
python src/generate_data.py
dvc add data/raw.csv
dvc push
dvc repro
dvc dag
dvc metrics show
python -m unittest discover -s tests -v
```

Ожидаемый результат для параметров по умолчанию:

| Значение | Результат |
|---|---:|
| Строк после фильтра `min_value=100` | 901 |
| Train при `test_ratio=0.2` | 720 |
| Test | 181 |
| Среднее модели | 459.5 |
| MAE | 450.5 |

Повторный `dvc repro` должен сообщить, что стадии актуальны.

После первого `dvc add` добавить в Git только metadata и конфигурацию, но не сам CSV:

```bash
git add hw3/data/.gitignore hw3/data/raw.csv.dvc
git add hw3/.dvc hw3/.dvcignore hw3/.gitattributes hw3/.gitignore
git add hw3/dvc.yaml hw3/params.json hw3/src hw3/tests hw3/README.md
```

## Эксперимент с параметрами

Измените `split.test_ratio` с `0.2` на `0.3`, затем выполните:

```bash
dvc status
dvc repro
dvc params diff
dvc metrics diff
```

`prepare` должна остаться актуальной, а `split`, `train` и `evaluate` — выполниться заново. В этом искусственном наборе MAE останется `450.5`: границы train/test сдвигаются одинаково. Чтобы увидеть изменение метрики, поменяйте `prepare.min_value` со `100` на `200`; ожидаемая MAE — `400.5`.

## Проверка восстановления данных

Сначала убедитесь, что `dvc push` завершился успешно. Затем в чистом клоне:

```bash
git clone <REPOSITORY_URL> mlops-copy
cd mlops-copy/hw3
dvc pull
dvc repro
```

До `dvc pull` исходного CSV в рабочем каталоге быть не должно. После загрузки в нём должно быть 1000 строк.

Локальный remote `../.dvc-storage` подходит для демонстрации на одной машине, но не переносится на другой компьютер. Для настоящего чистого клона используйте общий S3-compatible remote.

## Вариант с RustFS/S3

Создайте бакет и передайте credentials только через окружение. Значения из лекции не использовать.

```bash
read -r -p 'Access key: ' AWS_ACCESS_KEY_ID
read -r -s -p 'Secret key: ' AWS_SECRET_ACCESS_KEY
printf '\n'
export AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY

dvc remote modify storage url s3://test-bucket/hw3
dvc remote modify storage endpointurl http://127.0.0.1:9000
dvc push

unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY
```

Изменения URL попадут в `.dvc/config`. Для персонального адреса, который не должен коммититься, используйте `--local`; он сохранится в `.dvc/config.local`, игнорируемом DVC:

```bash
dvc remote modify --local storage endpointurl http://127.0.0.1:9000
```

Не записывайте access key и secret key в `.dvc/config`.

## Мини-эксперимент Git LFS

Он независим от DVC и создаётся во временном каталоге:

```bash
lab=$(mktemp -d)
git init "$lab/lfs-demo"
cd "$lab/lfs-demo"
git lfs install --local
dd if=/dev/urandom of=model.bin bs=1M count=2 status=none
git lfs track "*.bin"
git add .gitattributes model.bin
git commit -m "Track binary model with LFS"
git cat-file -p HEAD:model.bin
git lfs ls-files
```

`git cat-file` должен показать небольшой LFS pointer с `oid sha256` и размером исходного файла, а не бинарное содержимое. Каталог временный; удаляйте его только после проверки, что он не содержит нужных данных.

## Проверки

Быстрые проверки из корня репозитория:

```bash
uv run python -m unittest discover -s hw3/tests -v
uv run ruff check hw3
uv run ruff format --check hw3
uv run ty check hw3/src
```

Полная проверка дополнительно требует установленного DVC:

```bash
cd hw3
dvc repro
dvc status
dvc dag
```

## Очистка

Выходы пайплайна восстанавливаются командой `dvc repro`, поэтому их можно удалить вручную после просмотра. Не удаляйте `.dvc-storage` до проверки `dvc push`: это единственная локальная копия remote. Команды удаления remote, контейнерных volumes и бакетов намеренно не автоматизированы.
