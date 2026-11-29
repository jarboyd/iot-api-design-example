
import grpc

from concurrent.futures import ThreadPoolExecutor
from charge_point.charge_point_service import ChargePointService

from charge_point import charge_point_pb2_grpc

PORT = 50052

def serve():
    server = grpc.server(ThreadPoolExecutor(max_workers=10))

    charge_point_pb2_grpc.add_ChargePointServiceServicer_to_server(
        ChargePointService(), server
    )

    server.add_insecure_port(f"[::]:{PORT}")
    server.start()

    print(f"ChargePointService running on port {PORT}")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
