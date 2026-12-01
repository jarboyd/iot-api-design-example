import grpc

from charging_session import charging_session_pb2, charging_session_pb2_grpc
from charging_session.charging_session_server import PORT

with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = charging_session_pb2_grpc.ChargingSessionServiceStub(channel)

    try:
        stub.GetChargingSession(charging_session_pb2.GetChargingSessionRequest(session_id="CS-unknown"), timeout=5)
    except grpc.RpcError as e:
        print(f"Fehler: {e.code().name} - {e.details()}")

    session = stub.GetChargingSession(charging_session_pb2.GetChargingSessionRequest(session_id="CS-a1b2"), timeout=5)
    print(f"Danach weiter erreichbar: {session.session_id}")
