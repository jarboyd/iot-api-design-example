import grpc

from metering import metering_pb2
from metering import metering_pb2_grpc


class MeteringService(metering_pb2_grpc.MeteringServiceServicer):
    def __init__(self):
        pass

    def LogMeasurement(self, request, context) -> metering_pb2.Measurement:
        raise NotImplementedError()

    def GetMeasurements(self, request, context) -> metering_pb2.GetMeasurementsResponse:
        raise NotImplementedError()

    def GetMeasurementsStream(self, request, context):
        raise NotImplementedError()
