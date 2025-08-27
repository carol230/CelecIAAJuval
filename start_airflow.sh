#!/bin/bash
echo " Iniciando Airflow para proyecto CELEC..."
echo
echo "Dashboard estará disponible en:"
echo "  - Airflow UI: http://localhost:8080 (admin/celec123)"  
echo "  - MLflow UI: http://localhost:5000"
echo

# Verificar Docker
if ! docker ps >/dev/null 2>&1; then
    echo " Docker no está corriendo. Por favor iniciar Docker."
    exit 1
fi

# Inicializar Airflow
echo " Inicializando servicios..."
docker-compose -f docker-compose.airflow.yml --env-file .env.airflow up airflow-init

# Iniciar servicios
echo " Iniciando servicios de Airflow..."
docker-compose -f docker-compose.airflow.yml --env-file .env.airflow up -d

echo
echo " Airflow iniciado exitosamente!"
echo " Abrir dashboard: http://localhost:8080"
echo " MLflow disponible en: http://localhost:5000"
echo
echo "Para detener: ./stop_airflow.sh"
