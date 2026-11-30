from metering import metering_pb2

import queue


class MeteringRepository:
    def __init__(self) -> None:
        self._measurements = {
            "M-a1b2": metering_pb2.Measurement(
                measurement_id="M-a1b2",
                charging_session_id="CS-a1b2",
                power_w=60,
                temperature_c=26.4,
                timestamp_unix=1234567890,
                total_energy_wh=30000,
            )
        }
        self._observers = []

    def add_measurement(self, measurement: metering_pb2.Measurement) -> None:
        self._measurements[measurement.measurement_id] = measurement
        for charging_session_id, q in list(self._observers):
            if charging_session_id == measurement.charging_session_id:
                q.put(measurement)

    def list_measurements(
        self, charging_session_id: str
    ) -> list[metering_pb2.Measurement]:
        return [
            m
            for m in self._measurements.values()
            if m.charging_session_id == charging_session_id
        ]

    def stream_measurements(self, charging_session_id: str):
        q = queue.Queue()
        observer = (charging_session_id, q)
        self._observers.append(observer)
        try:
            for m in self.list_measurements(charging_session_id):
                yield m
            while True:
                measurement = q.get()
                yield measurement
        finally:
            if observer in self._observers:
                self._observers.remove(observer)
