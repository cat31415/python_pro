from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Sensor(BaseModel):
    id = str
    zona = str
    limit_c = int

app = FastAPI()

sensors = {
    "T-01": {
        "zone": "line-a",
        "limit_c": 75.0,
        "readings_c": [68.0, 72.0, 80.0],
    },
    "T-02": {
        "zone": "line-a",
        "limit_c": 80.0,
        "readings_c": [78.0, 81.0],
    },
    "T-03": {
        "zone": "line-b",
        "limit_c": 70.0,
        "readings_c": [],
    },
}


@app.get("/sensors")
def list_sensors(zone: str | None = None) -> dict:
    if zone:
        result = {}
        for sensor, data in sensors.items():
            if data["zone"] == zone:
                result[sensor] = data
        return result
    return sensors

@app.post("/sensors/{sensor_id}/readings")
def add_reading(sensor_id: str, reading: float):
    if sensor_id not in sensors:
        raise HTTPException(status_code=404, detail="Sensor not found")
    sensors[sensor_id]["readings_c"].append(reading)
    return {"message": "Reading added successfully"}

@app.get("/sensors/{sensor_id}")
def get_idsensor(sensor_id):
    if sensor_id in sensors:
        raise HTTPException(status_code=404, detail="датчик не найден")
    return sensors[sensor_id]
        
@app.post("/sensors")
def new_sensor(sensor: Sensor):
    if sensor.id in sensors:
        raise HTTPException(status_code=404, detail="такой датчик уже есть")
    sensors[sensor.id] = {
        "zone" : sensor.zona,
        "limit_c" : sensor.limit_c
    }

@app.delete("/delet/{sensor_id}")
def delet(sensor_id):
    if sensor_id in sensors:
        raise HTTPException(status_code=404, detail="датчик не найден")
    sensors.pop(sensor_id)
    return sensors


# Задание 1: Создать эндпоинт для получения информации о конкретном датчике по его идентификатору.

# Задание 2: Создать эндпоинт для добавления нового датчика с указанием его идентификатора, зоны и предельной температуры.

# Задание 3: Создать эндпоинт для удаления датчика по его идентификатору.

# Задание 4: Создать эндпоинт для получения статистики по датчику(количество измерений, среднее значение, макс и мин значения).