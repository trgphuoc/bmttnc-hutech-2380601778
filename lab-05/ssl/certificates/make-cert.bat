@echo off
setlocal
cd /d "%~dp0"
set "OPENSSL=openssl"
where openssl >nul 2>&1
if errorlevel 1 set "OPENSSL=C:\Program Files\OpenSSL-Win64\bin\openssl.exe"
"%OPENSSL%" version
if errorlevel 1 (
    echo OpenSSL not found. Check installation and PATH.
    exit /b 1
)
if exist "server-cert.crt" if exist "server-key.key" (
    echo Certificate and key already exist. No files overwritten.
    exit /b 0
)
if exist "server-cert.crt" (
    echo Missing private key. Back up the existing certificate before regenerating the pair.
    exit /b 1
)
if exist "server-key.key" (
    echo Missing certificate. Back up the existing private key before regenerating the pair.
    exit /b 1
)
"%OPENSSL%" req -new -x509 -newkey rsa:2048 -noenc -keyout server-key.key -out server-cert.crt -days 365 -config server-cert.cnf
if errorlevel 1 exit /b 1
echo Certificate and private key generated successfully.
