# Build Your Own Text Editor - C/GCC Workspace

This workspace is configured for VS Code with MSYS2 GCC.

## Toolchain

- GCC: `C:\msys64\usr\bin\gcc.exe`
- GDB: `C:\msys64\usr\bin\gdb.exe`
- Source file: `src\kilo.c`
- Output binary: `kilo.exe`

## VS Code Usage

1. Open this folder in VS Code.
2. Install the recommended `C/C++` extension if VS Code prompts you.
3. Press `Ctrl+Shift+B` and choose `build kilo` to compile.
4. Press `F5` and choose `Debug kilo` to debug with GDB.

## Terminal Usage

```powershell
$env:PATH = 'C:\msys64\usr\bin;' + $env:PATH
& 'C:\msys64\usr\bin\gcc.exe' -Wall -Wextra -pedantic -std=c99 -g .\src\kilo.c -o .\kilo.exe
.\kilo.exe
```

## Note For The Tutorial

The original `build your own text editor` tutorial targets POSIX APIs like `termios`.
On Windows, compile and run it with the MSYS2 environment, not the MinGW UCRT64 environment.
This setup uses `C:\msys64\usr\bin\gcc.exe`, which provides `termios.h`.
