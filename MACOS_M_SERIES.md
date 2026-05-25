# DeepFaceLive на macOS Apple Silicon

Эта копия подготовлена для запуска из исходников на Mac с процессорами Apple M-серии.
Официальный DeepFaceLive архивирован и из коробки рассчитан на Windows 10 + DirectX12; на macOS работает только исходниковый вариант без CUDA/DirectX.

## Установка

```bash
cd /Users/azly/mlsecops/demo
/opt/homebrew/bin/python3.10 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements-macos-apple-silicon.txt
```

`ffmpeg` и `ffprobe` должны быть доступны в `PATH`.

## Запуск

```bash
cd /Users/azly/mlsecops/demo
./run_macos.sh
```

Если macOS спросит доступ к камере, разрешите его для Terminal/Codex. Без этого модуль `Camera source` не увидит веб-камеру.
Итоговый кадр открывается отдельным Qt-окном `DeepFaceLive output`; его можно растягивать независимо от основного интерфейса. Если окно закрыто, откройте его снова через `File -> Show output window`.

## Что ожидать на M3 Pro

- В списке ONNX-устройств может появиться `Apple Silicon [CoreML]` и `CPU`. Если выбранный CoreML-модуль падает на конкретной модели, переключите соответствующий блок на `CPU`.
- Для CoreML включен cache в `userdata/coreml_cache`; это сохраняет работу `Face swap (DFM)` на `Apple Silicon [CoreML]`.
- Face merger использует OpenCL. На M3 Pro должен отображаться `[0] Apple M3 Pro`.
- Готовые `.dfm` модели скачиваются самим приложением из GitHub Releases при выборе модели. Для этого нужен интернет.
- Производительность на macOS ниже, чем у официальной Windows-сборки с DirectX12/NVIDIA. Для первого запуска лучше начинать с видеофайла или камеры 640x480 и небольшого разрешения лица.

## Типовой порядок в интерфейсе

1. `File source` или `Camera source`: выберите видеофайл либо индекс камеры.
2. `Face detector`: выберите детектор и устройство, начните с `CPU`, затем попробуйте `Apple Silicon [CoreML]`.
3. `Face marker`: выберите маркер и устройство.
4. `Face swap DFM` или `Face swap Insight`: выберите модель/фото и устройство.
5. `Face merger`: если OpenCL дает ошибки, переключите на `CPU`.
6. `Stream output`: включите вывод в окно или файл.

## Что было изменено для macOS

- Добавлен файл зависимостей `requirements-macos-apple-silicon.txt`.
- Добавлен запускатель `run_macos.sh`.
- Исправлены импорты `collections.abc.Iterable` для Python 3.10+.
- Исправлены устаревшие алиасы `np.int`/`np.float` для современных NumPy.
- Добавлено отображение `CoreMLExecutionProvider`, если установленный `onnxruntime` его предоставляет.
- Добавлен CoreML cache directory для ONNX Runtime.
- Добавлено отдельное окно итогового кадра.
