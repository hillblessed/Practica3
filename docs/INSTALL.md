---
---

# Установка и запуск

Для работы в Windows установите [Python 3](https://www.python.org/downloads/) и [Git](https://git-scm.com/downloads/win). При установке Python включите добавление в PATH. После установки откройте новое окно PowerShell.

1. Проверьте программы:

   ```powershell
   python --version
   git --version
   ```

2. Получите проект:

   ```powershell
   git clone https://github.com/hillblessed/Practica3.git
   cd Practica3
   ```

   Можно также скачать архив через кнопку **Code → Download ZIP**, распаковать его и открыть PowerShell в распакованной папке.

3. Запустите калькулятор:

   ```powershell
   python main.py
   ```

   Установка пакетов и виртуальное окружение не требуются.

4. Выберите `1` и введите `2`, затем `3`. Программа должна вывести `Результат: 5.0`. Пункт `0` завершает работу.

## Возможные проблемы

| Что произошло | Что проверить |
| --- | --- |
| PowerShell не распознаёт `python` или открывает Microsoft Store | Установите Python, проверьте добавление в PATH и перезапустите PowerShell. Если установлен Python Launcher, попробуйте `py -3 main.py`. |
| PowerShell не распознаёт `git` | Установите Git for Windows и откройте новый PowerShell либо скачайте ZIP. |
| Python не может открыть `main.py` | Выполните `Get-ChildItem` и перейдите в папку, где находятся `main.py` и `test_main.py`. |
| В текущей папке уже есть `Practica3` | Перейдите в существующую копию или укажите другое имя при клонировании. |

Дальше можно открыть [руководство пользователя](USER_GUIDE.md) и [инструкцию по тестированию](TESTING.md).
