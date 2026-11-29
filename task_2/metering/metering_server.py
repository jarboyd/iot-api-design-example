import grpc

from concurrent.futures import ThreadPoolExecutor
from metering.metering_service import MeteringService

from metering import metering_pb2_grpc

PORT = 50054


def serve():
    server = grpc.server(ThreadPoolExecutor(max_workers=10))

    metering_pb2_grpc.add_MeteringServiceServicer_to_server(MeteringService(), server)

    server.add_insecure_port(f"[::]:{PORT}")
    server.start()

    print(f"MeteringService running on port {PORT}")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
