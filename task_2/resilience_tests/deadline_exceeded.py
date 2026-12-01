import time
from concurrent.futures import ThreadPoolExecutor

import grpc

from charge_point import charge_point_pb2_grpc
from charge_point.charge_point_server import PORT as CHARGE_POINT_PORT
from charge_point.charge_point_service import ChargePointService
from charging_session import charging_session_pb2, charging_session_pb2_grpc
from charging_session.charging_session_server import PORT


class SlowChargePointService(ChargePointService):
    def ReserveChargePoint(self, request, context):
        time.sleep(3)
        return super().ReserveChargePoint(request, context)


server = grpc.server(ThreadPoolExecutor(max_workers=10))
charge_point_pb2_grpc.add_ChargePointServiceServicer_to_server(SlowChargePointService(), server)
server.add_insecure_port(f"[::]:{CHARGE_POINT_PORT}")
server.start()

with grpc.insecure_channel(f"localhost:{PORT}") as channel:
    stub = charging_session_pb2_grpc.ChargingSessionServiceStub(channel)

    try:
        stub.CreateChargingSession(charging_session_pb2.CreateChargingSessionRequest(
            charge_point_id="CP-001",
            tariff_id="T-123"
        ), timeout=1)
    except grpc.RpcError as e:
        print(f"Fehler: {e.code().name} - {e.details()}")

    sessions = stub.ListChargingSessions(charging_session_pb2.ListChargingSessionRequest(offset=0, limit=10), timeout=5)
    print(f"Danach weiter erreichbar: {sessions.total_count} Ladevorgang/Ladevorgänge")

server.stop(0)
