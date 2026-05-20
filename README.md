# Volt - Data Warehouse

Este repositorio contiene el conjunto de datos preprocesados del proyecto integrador **Volt**, un perro mecánico desarrollado con Arduino.

## Contenido

- `datos/volt_datos_crudos.csv`: datos originales de prueba.
- `datos/volt_datos_preprocesados.csv`: datos limpios y estandarizados.
- `scripts/preprocesar_volt.py`: script utilizado para limpiar los datos.

## Objetivo

Organizar los datos generados por Volt para utilizarlos en un modelo de Data Warehouse con esquema estrella.

## Datos incluidos

Los datos registran movimientos, sensores, distancia, batería, duración, estado del robot y errores detectados durante pruebas.

## Herramientas

- Python
- Pandas
- CSV
- SQLite o MySQL para una futura carga al Data Warehouse
