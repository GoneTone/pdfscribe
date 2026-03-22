@echo off
setlocal enabledelayedexpansion

REM PDF Extract — Cross-platform build script (Windows)
REM Builds standalone binaries for all 6 target platforms.
REM Requirements: Go 1.21+

set "SCRIPT_DIR=%~dp0"
set "SRC_DIR=%SCRIPT_DIR%skills\pdf-to-md\scripts\src\pdf-extract"
set "DIST_DIR=%SCRIPT_DIR%skills\pdf-to-md\scripts"
set "FAILED=0"

REM Check Go installation
where go >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Go is not installed. Please install Go 1.21+ from https://go.dev/dl/
    pause
    exit /b 1
)

for /f "tokens=3" %%v in ('go version') do echo Go version: %%v

REM Download dependencies
echo Downloading dependencies...
pushd "%SRC_DIR%"
go mod download
if %errorlevel% neq 0 (
    echo Error: Failed to download dependencies.
    popd
    pause
    exit /b 1
)
popd

REM Create dist directory
if not exist "%DIST_DIR%" mkdir "%DIST_DIR%"

echo.
echo Building 6 targets...
echo ========================

REM Build each target
call :build windows amd64 .exe
call :build windows arm64 .exe
call :build linux amd64 ""
call :build linux arm64 ""
call :build darwin amd64 ""
call :build darwin arm64 ""

echo.
echo ========================
if !FAILED! neq 0 (
    echo Build finished with !FAILED! failure^(s^).
    pause
    exit /b 1
)
echo Build complete! Output: %DIST_DIR%\
for %%f in ("%DIST_DIR%\pdf-extract-*") do echo   %%~nxf  (%%~zf bytes)
pause
goto :eof

:build
set "GOOS=%~1"
set "GOARCH=%~2"
set "EXT=%~3"
set "OUTPUT=%DIST_DIR%\pdf-extract-%GOOS%-%GOARCH%%EXT%"
echo   %GOOS%/%GOARCH%...
pushd "%SRC_DIR%"
go build -o "%OUTPUT%" .
popd
if %errorlevel% neq 0 (
    echo   %GOOS%/%GOARCH%... FAILED
    set /a FAILED+=1
) else (
    echo   %GOOS%/%GOARCH%... OK
)
goto :eof
