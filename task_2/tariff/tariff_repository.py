from tariff import tariff_pb2


class TariffRepository:
    def __init__(self) -> None:
        self._tariffs = {
            "T-a1b2": tariff_pb2.Tariff(
                tariff_id="T-a1b2",
                price_per_kwh_ct=25,
            )
        }

    def add_tariff(self, tariff: tariff_pb2.Tariff):
        self._tariffs[tariff.tariff_id] = tariff

    def get_tariff(self, tariff_id: str) -> tariff_pb2.Tariff | None:
        return self._tariffs.get(tariff_id)

    def list_tariffs(self) -> list[tariff_pb2.Tariff]:
        return list(self._tariffs.values())
