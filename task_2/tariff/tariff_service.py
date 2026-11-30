from uuid import uuid4

import grpc

from tariff import tariff_pb2
from tariff import tariff_pb2_grpc
from tariff.tariff_repository import TariffRepository


class TariffService(tariff_pb2_grpc.TariffServiceServicer):
    def __init__(self) -> None:
        self.repository = TariffRepository()

    def CreateTariff(
        self, request: tariff_pb2.CreateTariffRequest, context
    ) -> tariff_pb2.Tariff:
        tariff = tariff_pb2.Tariff(
            tariff_id=str(uuid4()),
            price_per_kwh_ct=request.price_per_kwh_ct,
        )

        self.repository.add_tariff(tariff)

        return tariff

    def GetTariff(
        self, request: tariff_pb2.GetTariffRequest, context
    ) -> tariff_pb2.Tariff | None:
        if not request.tariff_id:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "tariff ID is required")

        tariff = self.repository.get_tariff(request.tariff_id)

        if tariff is None:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                f"Tariff with ID {request.tariff_id} does not exist",
            )

        return tariff

    def GetTariffs(
        self, request: tariff_pb2.GetTariffsRequest, context
    ) -> tariff_pb2.GetTariffsResponse:
        tariffs = self.repository.list_tariffs()

        return tariff_pb2.GetTariffsResponse(tariffs=tariffs)
