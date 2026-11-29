from concurrent.futures import ThreadPoolExecutor
from charging_session.charging_session_service import ChargingSessionService
import grpc
from charging_session import charging_session_pb2_grpc

PORT = 50051

def serve():
    server = grpc.server(ThreadPoolExecutor(max_workers=10))

    charging_session_pb2_grpc.add_ChargingSessionServiceServicer_to_server(ChargingSessionService(), server)

    server.add_insecure_port(f"[::]:{PORT}")
    server.start()

    print(f"ChargingSessionService running on port {PORT}")

    server.wait_for_termination()

if __name__ == "__main__":
    serve()