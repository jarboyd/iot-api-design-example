import grpc

from tariff import tariff_pb2
from tariff import tariff_pb2_grpc


class TariffService(tariff_pb2_grpc.TariffServiceServicer):
    def __init__(self) -> None:
        pass

    def CreateTariff(self, request, context) -> tariff_pb2.Tariff:
        raise NotImplementedError()

    def GetTariff(self, request, context) -> tariff_pb2.Tariff:
        raise NotImplementedError()

    def GetTariffs(self, request, context) -> tariff_pb2.GetTariffsResponse:
        raise NotImplementedError()
