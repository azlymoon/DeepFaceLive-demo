# DeepFaceLive Demo for macOS Apple Silicon

Адаптированная сборка [DeepFaceLive](https://github.com/iperov/DeepFaceLive) для запуска из исходников на macOS с процессорами Apple Silicon: M1, M2, M3 и новее.

Проект предназначен для realtime face swap/face animation из камеры или видеофайла. В этой версии добавлены правки для macOS, Python 3.10+, PyQt6, современных NumPy/ONNX Runtime, CoreML Execution Provider и отдельного resizable output window.

## Что изменено

- Добавлен запуск через `run_macos.sh`.
- Добавлены зависимости для macOS Apple Silicon.
- Исправлены несовместимости Python 3.10+/NumPy/PyQt6.
- Добавлено отображение `Apple Silicon [CoreML]` в ONNX Runtime устройствах.
- Для CoreML включен writable cache в `userdata/coreml_cache`, чтобы большие модели не падали на сохранении CoreML-графа.
- Итоговый кадр открывается в отдельном окне `DeepFaceLive output`; его можно растягивать и выводить отдельно от основного интерфейса.
- Первый запуск автоматически склеивает split-модели из `modelhub/**.part*`.

## Требования

- macOS на Apple Silicon.
- Homebrew.
- Python 3.10 из Homebrew.
- `ffmpeg` и `ffprobe` в `PATH`.

Установка системных зависимостей:

```bash
brew install python@3.10 ffmpeg
```

## Установка

```bash
git clone https://github.com/azlymoon/DeepFaceLive-demo.git
cd DeepFaceLive-demo

/opt/homebrew/bin/python3.10 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements-macos-apple-silicon.txt
```

## Запуск

```bash
./run_macos.sh
```

При первом запуске скрипт создаст `userdata/` и выполнит:

```bash
.venv/bin/python main.py dev merge_large_files
```

Это нужно, потому что часть больших ONNX/PTH/YAML моделей хранится в репозитории split-файлами, чтобы их можно было пушить в GitHub без Git LFS.

Если macOS спросит доступ к камере, разрешите его для Terminal/iTerm/Codex или другого приложения, из которого запускается скрипт.

## Базовая настройка в интерфейсе

1. Включите `Camera source` или `File source`.
2. В `Face detector` выберите `YoloV5` и устройство `Apple Silicon [CoreML]`.
3. В `Face marker` выберите `Google FaceMesh` и `Apple Silicon [CoreML]`.
4. В `Face swap (DFM)` выберите устройство `Apple Silicon [CoreML]` и модель. Готовые `.dfm` модели скачиваются приложением в `userdata/dfm_models`.
5. В `Face merger` выберите OpenCL устройство вроде `[0] Apple M3 Pro`.
6. В `Stream output` выберите источник `Merged frame` или `Swapped face` и режим `window`.

Отдельное окно результата открывается автоматически. Если оно было закрыто, откройте его через меню:

```text
File -> Show output window
```

## Структура runtime-файлов

Эти файлы создаются локально и не должны попадать в Git:

- `.venv/` - Python virtualenv.
- `userdata/settings/` - локальные настройки интерфейса.
- `userdata/dfm_models/` - скачанные DFM-модели.
- `userdata/coreml_cache/` - cache CoreML Execution Provider.
- Склеенные большие модели: `modelhub/onnx/**.onnx`, `modelhub/torch/**.pth`, `modelhub/cv/**/lbfmodel.yaml`, если рядом есть `.part*`.

## Troubleshooting

Если камера не видна:

```bash
System Settings -> Privacy & Security -> Camera
```

Разрешите доступ приложению, из которого запускается `./run_macos.sh`.

Если CoreML снова упал на сохранении модели:

```bash
rm -rf userdata/coreml_cache
./run_macos.sh
```

Если склеенные модели отсутствуют или повреждены:

```bash
.venv/bin/python main.py dev merge_large_files
```

Если окно результата не видно:

```text
File -> Show output window
```

## Подготовка к пушу

Репозиторий настроен на:

```text
https://github.com/azlymoon/DeepFaceLive-demo.git
```

Пуш:

```bash
git push -u origin main
```

## Примечания

Это demo/fork исходного DeepFaceLive, а не официальный macOS-релиз. Производительность зависит от конкретной модели, разрешения камеры, выбранных блоков и того, сколько узлов ONNX Runtime сможет отдать в CoreML/OpenCL.
