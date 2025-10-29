#!/bin/bash

# This script generates sample employee data for testing purposes.

# Define sample employee data
employees=(
    '{"employee_id": "XY-1001", "name": "Ana Pérez", "role": "Ingeniera DevOps", "photo_url": "https://example.com/ana.jpg", "status": "active"}'
    '{"employee_id": "XY-1002", "name": "Luis Gómez", "role": "Desarrollador Backend", "photo_url": "https://example.com/luis.jpg", "status": "active"}'
    '{"employee_id": "XY-1003", "name": "María López", "role": "Diseñadora UX", "photo_url": "https://example.com/maria.jpg", "status": "inactive"}'
    '{"employee_id": "XY-1004", "name": "Carlos Ruiz", "role": "Gerente de Proyectos", "photo_url": "https://example.com/carlos.jpg", "status": "active"}'
)

# Loop through the sample data and print it
for employee in "${employees[@]}"; do
    echo "$employee"
done

# Note: In a real implementation, you would save this data to your database or use it in your application.