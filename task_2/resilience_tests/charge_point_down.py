import grpc

from charging_session import charging_session_pb2, charging_session_pb2_grpc
from charging_session.charging_session_server import PORT

with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = charging_session_pb2_grpc.ChargingSessionServiceStub(channel)

    try:
        stub.CreateChargingSession(charging_session_pb2.CreateChargingSessionRequest(
            charge_point_id="CP-001",
            tariff_id="T-123"
        ), timeout=5)
    except grpc.RpcError as e:
        print(f"Fehler: {e.code().name} - {e.details()}")

    sessions = stub.ListChargingSessions(charging_session_pb2.ListChargingSessionRequest(offset=0, limit=10), timeout=5)
    print(f"Danach weiter erreichbar: {sessions.total_count} Ladevorgang/Ladevorgänge")
