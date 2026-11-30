import time

import grpc
from metering import metering_pb2, metering_pb2_grpc

from metering.metering_server import PORT


def print_measurement(measurement: metering_pb2.Measurement) -> None:
    print(
        f"\tID: {measurement.measurement_id}"
        f"\tCharging Session ID: {measurement.charging_session_id}"
        f"\tTimestamp: {measurement.timestamp_unix}"
        f"\tTemperature (C): {measurement.temperature_c}"
        f"\tPower (W): {measurement.power_w}"
        f"\tEnergy (Wh): {measurement.total_energy_wh}"
    )


with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = metering_pb2_grpc.MeteringServiceStub(channel)

    for m in stub.GetMeasurementsStream(
        metering_pb2.GetMeasurementsRequest(charging_session_id="CS-a1b2")
    ):
        print_measurement(m)

    print("---------------------------------------------------------")
