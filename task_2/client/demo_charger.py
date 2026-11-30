import random
import time

import grpc
from tariff import tariff_pb2, tariff_pb2_grpc
from metering import metering_pb2, metering_pb2_grpc

from tariff.tariff_server import PORT as TARIFF_PORT
from metering.metering_server import PORT as METERING_PORT

with grpc.insecure_channel(f"localhost:{TARIFF_PORT}") as tariff_channel:
    stub = tariff_pb2_grpc.TariffServiceStub(tariff_channel)

    for _ in range(3):
        tariff: tariff_pb2.Tariff = stub.CreateTariff(
            tariff_pb2.CreateTariffRequest(price_per_kwh_ct=random.randrange(20, 60))
        )
        print(f"Tariff {tariff.tariff_id} created with price {tariff.price_per_kwh_ct}")

    print("---------------------------------------------------------")

session_id = input("Enter session_id: ")

with grpc.insecure_channel(f"localhost:{METERING_PORT}") as channel:
    stub = metering_pb2_grpc.MeteringServiceStub(channel)

    for _ in range(10):
        measurement: metering_pb2.Measurement = stub.LogMeasurement(
            metering_pb2.LogMeasurementRequest(
                charging_session_id=session_id,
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
