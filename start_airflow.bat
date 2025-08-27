@echo off
echo  Iniciando Airflow para proyecto CELEC...
echo.
echo Dashboard estará disponible en:
echo   - Airflow UI: http://localhost:8080 (admin/celec123)
echo   - MLflow UI: http://localhost:5000
echo.

REM Asegurar que Docker esté corriendo
docker ps >nul 2>&1
if %errorlevel% neq 0 (
    echo X Docker no está corriendo. Por favor iniciar Docker Desktop.
    pause
    exit /b 1
)

REM Inicializar Airflow
echo  Inicializando servicios...
docker-compose -f docker-compose.airflow.yml --env-file .env.airflow up airflow-init

REM Iniciar servicios
echo  Iniciando servicios de Airflow...
docker-compose -f docker-compose.airflow.yml --env-file .env.airflow up -d

echo.
echo  Airflow iniciado exitosamente!
echo  Abrir dashboard: http://localhost:8080
echo  MLflow disponible en: http://localhost:5000
echo.
echo Para detener: stop_airflow.bat
pause
