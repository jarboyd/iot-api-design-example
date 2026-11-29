import grpc
from charging_session import charging_session_pb2, charging_session_pb2_grpc

from charging_session.charging_session_server import PORT


def print_charging_session(charging_session: charging_session_pb2.ChargingSession) -> None:
    print(
        f"  ID: {charging_session.session_id}, "
        f"Ladesäule: {charging_session.charge_point_id or '-'}, "
        f"Status: {charging_session_pb2.ChargingSessionState.Name(charging_session.charging_state)}, "
        f"Tarif: {charging_session.tariff.tariff_id} ({charging_session.tariff.price_per_kwh_in_cents} ct/kWh), "
        f"Geladen: {charging_session.charged_kwh_count} kWh"
    )


with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = charging_session_pb2_grpc.ChargingSessionServiceStub(channel)

    # Create charging session
    charging_session = stub.CreateChargingSession(charging_session_pb2.CreateChargingSessionRequest(
        charge_point_id="CP-001",
        tariff=charging_session_pb2.Tariff(
            tariff_id="T-123",
            price_per_kwh_in_cents=38
        )
    ), timeout=5)
    created_session_id = charging_session.session_id
    print(f"Charging session {created_session_id} created")

    print("---------------------------------------------------------")

    # Create charging session on blocked charge point
    try:
        charging_session = stub.CreateChargingSession(charging_session_pb2.CreateChargingSessionRequest(
            charge_point_id="CP-001",
            tariff=charging_session_pb2.Tariff(
                tariff_id="T-456",
                price_per_kwh_in_cents=41
            )
        ), timeout=5)
        print(f"Charging session {charging_session.session_id} created")
    except grpc.RpcError as e:
        print(f"Error creating charging session: {e.code().name} - {e.details()}")

    print("---------------------------------------------------------")

    # Get the previously created charging session
    charging_session = stub.GetChargingSession(charging_session_pb2.GetChargingSessionRequest(
        session_id=created_session_id
    ), timeout=5)
    print(f"Charging session {created_session_id} found:")
    print_charging_session(charging_session)

    print("---------------------------------------------------------")

    # Get non-existing charging session
    try:
        stub.GetChargingSession(charging_session_pb2.GetChargingSessionRequest(
            session_id="CS-does-not-exist"
        ), timeout=5)
    except grpc.RpcError as e:
        print(f"Error getting charging session: {e.code().name} - {e.details()}")

    print("---------------------------------------------------------")

    # Get charging session without ID
    try:
        stub.GetChargingSession(charging_session_pb2.GetChargingSessionRequest(), timeout=5)
    except grpc.RpcError as e:
        print(f"Error getting charging session: {e.code().name} - {e.details()}")

    print("---------------------------------------------------------")

    # List charging sessions
    charging_session_list = stub.ListChargingSessions(charging_session_pb2.ListChargingSessionRequest(
        offset=0,
        limit=10
    ), timeout=5)
    print(f"{charging_session_list.total_count} charging session(s) found:")
    for charging_session in charging_session_list.charging_sessions:
        print_charging_session(charging_session)

    print("---------------------------------------------------------")

    # List charging sessions with pagination (second page, one element per page)
    charging_session_list = stub.ListChargingSessions(charging_session_pb2.ListChargingSessionRequest(
        offset=1,
        limit=1
    ), timeout=5)
    print(f"Page 2 (limit 1): {charging_session_list.total_count} charging session(s) found:")
    for charging_session in charging_session_list.charging_sessions:
        print_charging_session(charging_session)
