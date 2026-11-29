
import grpc
from charge_point import charge_point_pb2
from charge_point import charge_point_pb2_grpc

from charge_point.charge_point_repository import ChargePointRepository

class ChargePointService(charge_point_pb2_grpc.ChargePointServiceServicer):

    def __init__(self):
        self.repository = ChargePointRepository()


    def GetChargePoint(self, request, context):

        if not request.charge_point_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "charge point ID required"
            )

        charge_point = self.repository.get_charge_point(
            request.charge_point_id
        )

        if charge_point is None:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                "Charge point not found"
            )

        return charge_point_pb2.ChargePoint(
            charge_point_id=request.charge_point_id,
            status=charge_point["status"],
            location=charge_point["location"],
            max_power_kw=charge_point["max_power_kw"],
            current_session_id=charge_point["current_session_id"]
        )

    def ReserveChargePoint(self, request, context):

        metadata = dict(context.invocation_metadata())
        correlation_id = metadata.get("x-correlation-id", "unknown")
        print("ReserveChargePoint - Correlation ID:", correlation_id)

        if not request.charge_point_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Charge point ID is required"
            )

        if not request.session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Session ID is required"
            )

        try:
            charge_point = self.repository.reserve_charge_point(
                request.charge_point_id,
                request.session_id
            )

        except KeyError:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                "Charge point not found"
            )

        except ValueError:
            context.abort(
                grpc.StatusCode.FAILED_PRECONDITION,
                "Charge point is not available"
            )

        return charge_point_pb2.ChargePoint(
            charge_point_id=request.charge_point_id,
            status=charge_point["status"],
            location=charge_point["location"],
            max_power_kw=charge_point["max_power_kw"],
            current_session_id=charge_point["current_session_id"]
        )

    
    def OccupyChargePoint(self, request, context):

        if not request.charge_point_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Charge point ID is required"
            )

        if not request.session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Session ID is required"
            )

        try:
            charge_point = self.repository.occupy_charge_point(
                request.charge_point_id,
                request.session_id
            )

        except KeyError:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                "Charge point not found"
            )

        except ValueError as e:
            context.abort(
                grpc.StatusCode.FAILED_PRECONDITION,
                str(e)
            )

        return charge_point_pb2.ChargePoint(
            charge_point_id=request.charge_point_id,
            status=charge_point["status"],
            location=charge_point["location"],
            max_power_kw=charge_point["max_power_kw"],
            current_session_id=charge_point["current_session_id"]
        )

    
    def ReleaseChargePoint(self, request, context):

        if not request.charge_point_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Charge point ID is required"
            )

        if not request.session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "Session ID is required"
            )

        try:
            charge_point = self.repository.release_charge_point(
                request.charge_point_id,
                request.session_id
            )

        except KeyError:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                "Charge point not found"
            )

        except ValueError as e:
            context.abort(
                grpc.StatusCode.FAILED_PRECONDITION,
                str(e)
            )

        return charge_point_pb2.ChargePoint(
            charge_point_id=request.charge_point_id,
            status=charge_point["status"],
            location=charge_point["location"],
            max_power_kw=charge_point["max_power_kw"],
            current_session_id=charge_point["current_session_id"]
        )


