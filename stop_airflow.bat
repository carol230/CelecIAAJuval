@echo off
echo  Deteniendo servicios de Airflow...
docker-compose -f docker-compose.airflow.yml --env-file .env.airflow down
echo  Servicios detenidos
pause
