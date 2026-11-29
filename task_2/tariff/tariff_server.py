import grpc

from concurrent.futures import ThreadPoolExecutor
from tariff.tariff_service import TariffService

from tariff import tariff_pb2_grpc

PORT = 50053


def serve():
    server = grpc.server(ThreadPoolExecutor(max_workers=10))

    tariff_pb2_grpc.add_TariffServiceServicer_to_server(TariffService(), server)

    server.add_insecure_port(f"[::]:{PORT}")
    server.start()

    print(f"TariffService running on port {PORT}")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
