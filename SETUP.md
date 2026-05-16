# Jak uruchamiać projekt

## Wymagania

- MSYS2 zainstalowane w `C:\msys64`
- Pakiety MinGW (już zainstalowane):
  - `mingw-w64-x86_64-python` (3.14)
  - `mingw-w64-x86_64-python-numpy`, `scipy`, `matplotlib`, `pandas`
  - `cecpy` (zbudowane z patched source)

## Uruchamianie skryptów

W PowerShell:

```powershell
& "C:\msys64\usr\bin\bash.exe" -lc 'PATH="/mingw64/bin:$PATH" && cd /c/Users/grzes/Desktop/algorytmy_ewulocyjne && python NAZWA_SKRYPTU.py'
```

## Interpreter w VS Code

Ustaw interpreter Pythona na:

```
C:\msys64\mingw64\bin\python.exe
```

(Ctrl+Shift+P → "Python: Select Interpreter" → Enter Interpreter Path)

## Dlaczego MSYS2?

`cecpy` (bindings do cecxx) nie kompiluje się z MSVC na Windows (bugi: M_PI, filesystem::path, uint, ICE C1001). Jedyne działające rozwiązanie bez WSL to MinGW (MSYS2) + MinGW Python.

## Instalacja dodatkowych pakietów

```powershell
& "C:\msys64\usr\bin\bash.exe" -lc 'pacman -S mingw-w64-x86_64-python-NAZWA'
```

Lub przez pip:

```powershell
& "C:\msys64\usr\bin\bash.exe" -lc 'PATH="/mingw64/bin:$PATH" && pip install --break-system-packages NAZWA'
```
