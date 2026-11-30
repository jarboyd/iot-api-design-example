from uuid import uuid4

import grpc

from metering import metering_pb2
from metering import metering_pb2_grpc
from metering.metering_repository import MeteringRepository


class MeteringService(metering_pb2_grpc.MeteringServiceServicer):
    def __init__(self):
        self.repository = MeteringRepository()

    def LogMeasurement(
        self, request: metering_pb2.LogMeasurementRequest, context
    ) -> metering_pb2.Measurement:
        if not request.charging_session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT, "charging session ID is required"
            )

        # notify all observers

        measurement = metering_pb2.Measurement(
            measurement_id=str(uuid4()),
            charging_session_id=request.charging_session_id,
            power_w=request.power_w,
            temperature_c=request.temperature_c,
            timestamp_unix=request.timestamp_unix,
            total_energy_wh=request.total_energy_w,
        )

        self.repository.add_measurement(measurement)

        return measurement

    def GetMeasurements(
        self, request: metering_pb2.GetMeasurementsRequest, context
    ) -> metering_pb2.GetMeasurementsResponse:
        if not request.charging_session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT, "charging session ID is required"
            )

        measurements = self.repository.list_measurements(request.charging_session_id)

        response = metering_pb2.GetMeasurementsResponse(measurements)

        return response

    def GetMeasurementsStream(
        self, request: metering_pb2.GetMeasurementsRequest, context
    ):
        for m in self.repository.stream_measurements(request.charging_session_id):
            yield m
