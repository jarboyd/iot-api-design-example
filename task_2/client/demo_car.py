import grpc
from charging_session import charging_session_pb2, charging_session_pb2_grpc
from charge_point import charge_point_pb2, charge_point_pb2_grpc
from metering import metering_pb2, metering_pb2_grpc

from charging_session.charging_session_server import PORT as CHARGING_SESSION_PORT
from charge_point.charge_point_server import PORT as CHARGE_POINT_PORT
from metering.metering_server import PORT as METERING_PORT
from tariff.tariff_server import PORT as TARIFF_PORT
from tariff import tariff_pb2, tariff_pb2_grpc


def print_measurement(measurement: metering_pb2.Measurement) -> None:
    print(
        f"\tID: {measurement.measurement_id}"
        f"\tCharging Session ID: {measurement.charging_session_id}"
        f"\tTimestamp: {measurement.timestamp_unix}"
        f"\tTemperature (C): {measurement.temperature_c}"
        f"\tPower (W): {measurement.power_w}"
        f"\tEnergy (Wh): {measurement.total_energy_wh}"
    )


created_session_id = None
with grpc.insecure_channel(
    f"localhost:{CHARGING_SESSION_PORT}"
) as charging_session_channel:
    stub = charging_session_pb2_grpc.ChargingSessionServiceStub(
        charging_session_channel
    )

    cheapest_tariff_id = None
    with grpc.insecure_channel(f"localhost:{TARIFF_PORT}") as tariff_channel:
        tariff_stub = tariff_pb2_grpc.TariffServiceStub(tariff_channel)

        response: tariff_pb2.GetTariffsResponse = tariff_stub.GetTariffs(
            tariff_pb2.GetTariffsRequest()
        )

        cheapest_tariff_id = sorted(
            [t for t in response.tariffs], key=lambda t: t.price_per_kwh_ct
        )[0].tariff_id

        print(f"Found cheapest tariff with ID {cheapest_tariff_id}")

    # Create charging session
    charging_session = stub.CreateChargingSession(
        charging_session_pb2.CreateChargingSessionRequest(
            charge_point_id="CP-001",
            tariff_id=cheapest_tariff_id,
        ),
        timeout=5,
    )
    created_session_id = charging_session.session_id
    print(f"Charging session {created_session_id} created")

    print("---------------------------------------------------------")

with grpc.insecure_channel(f"localhost:{CHARGE_POINT_PORT}") as charge_point_channel:
    stub = charge_point_pb2_grpc.ChargePointServiceStub(charge_point_channel)

    request = charge_point_pb2.ReserveChargePointRequest(
        charge_point_id="CP-001", session_id=created_session_id
    )

with grpc.insecure_channel(f"localhost:{METERING_PORT}") as charging_session_channel:
    stub = metering_pb2_grpc.MeteringServiceStub(charging_session_channel)

    for m in stub.GetMeasurementsStream(
        metering_pb2.GetMeasurementsRequest(charging_session_id=created_session_id)
    ):
        print_measurement(m)

    print("---------------------------------------------------------")
