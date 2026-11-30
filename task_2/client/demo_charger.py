import time

import grpc
from metering import metering_pb2, metering_pb2_grpc

from metering.metering_server import PORT

with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = metering_pb2_grpc.MeteringServiceStub(channel)

    for i in range(10):
        measurement: metering_pb2.Measurement = stub.LogMeasurement(
            metering_pb2.LogMeasurementRequest(
                charging_session_id="CS-a1b2",
                total_energy_w=1000,
                timestamp_unix=1234567890,
                temperature_c=26.4,
                power_w=100,
            )
        )
        created_measurement_id = measurement.measurement_id
        print(f"Measurement {created_measurement_id} logged")
        time.sleep(2)

    print("---------------------------------------------------------")
