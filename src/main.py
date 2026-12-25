from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, responses, status

from src.models.inside_humidity_measurement import InsideHumidityMeasurement
from src.models.inside_humidity_measurement_request import InsideHumidityMeasurementRequest
app = FastAPI()

measurements = []



@app.get("/api/measurements/inside/humidity", response_model=list[InsideHumidityMeasurement])
def get_all_measurements():
    return sorted(measurements, key=lambda measurement: measurement.timestamp, reverse=True)

@app.get("/api/measurements/inside/humidity/{measurement_id}", response_model=InsideHumidityMeasurement)
def get_measurement(measurement_id: UUID):
    measurement = next(
        (
            measurement
            for measurement in measurements
            if measurement.measurement_id == measurement_id
        ),
        None

    )

    if measurement is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Measurement Not Found")

    return measurement

@app.post("/api/measurements/inside/humidity", response_model=InsideHumidityMeasurement, status_code=status.HTTP_200_OK)
def save_measurement(request: InsideHumidityMeasurementRequest):
    measurement = InsideHumidityMeasurement(
        meausurement_id=uuid4(),
        device_id=request.device_id,
        timestamp=request.timestamp,
        location=request.location,
        type=request.type,
        value=request.value,
        unit=request.unit,   
    )

    measurements.append(measurement)

    return measurement