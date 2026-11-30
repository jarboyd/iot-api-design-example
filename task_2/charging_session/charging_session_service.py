from uuid import uuid4
from charging_session.charging_session_repository import ChargingSessionRepository
from charge_point.charge_point_server import PORT as CHARGE_POINT_SERVICE_PORT

import grpc
from charging_session import charging_session_pb2, charging_session_pb2_grpc
import charge_point.charge_point_pb2 as cp_pb2
import charge_point.charge_point_pb2_grpc as cp_pb2_grpc


class ChargingSessionService(charging_session_pb2_grpc.ChargingSessionServiceServicer):

    def __init__(self):
        self.repository = ChargingSessionRepository()

    def CreateChargingSession(self, request: charging_session_pb2.CreateChargingSessionRequest, context):

        if not request.charge_point_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "charge point ID is required"
            )

        if not request.tariff_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "tariff ID is required"
            )

        # charge point call
        with grpc.insecure_channel(f"localhost:{CHARGE_POINT_SERVICE_PORT}") as channel:
            cp_stub = cp_pb2_grpc.ChargePointServiceStub(channel)
            try:
                session_id = str(uuid4())
                
                charge_point = cp_stub.ReserveChargePoint(cp_pb2.ReserveChargePointRequest(
                    charge_point_id=request.charge_point_id,
                    session_id=session_id
                ), timeout=context.time_remaining())

                charging_session = charging_session_pb2.ChargingSession(
                    session_id=session_id,
                    charge_point_id=charge_point.charge_point_id,
                    charging_state=charging_session_pb2.CHARGING_SESSION_STATE_PENDING,
                    tariff_id=request.tariff_id,
                    charged_kwh_count=0
                )

                self.repository.add_charging_session(charging_session)

                return charging_session
            except grpc.RpcError as e:
                code = e.code()

                if code in (
                    grpc.StatusCode.INVALID_ARGUMENT, # Fehlendes Argument
                    grpc.StatusCode.NOT_FOUND, # Ladesäule nicht gefunden
                    grpc.StatusCode.FAILED_PRECONDITION # Läudesäule nicht verfügbar
                ):
                    # fachliche fehler, wird an Client weitergegeben
                    context.abort(e.code(), e.details())
                else:
                    # unerwartete Fehler
                    raise

    def GetChargingSession(self, request: charging_session_pb2.GetChargingSessionRequest, context):

        if not request.session_id:
            context.abort(
                grpc.StatusCode.INVALID_ARGUMENT,
                "charging session ID is required"
            )

        charging_session = self.repository.get_charging_session(request.session_id)

        if charging_session is None:
            context.abort(grpc.StatusCode.NOT_FOUND, f"Charging session with ID {request.session_id} does not exist")

        return charging_session

    def ListChargingSessions(self, request: charging_session_pb2.ListChargingSessionRequest, context):
        offset = request.offset
        limit = request.limit

        if offset < 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "Offset must not be negative")

        if limit <= 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "Limit must be greater than 0")

        charging_sessions = self.repository.list_charging_sessions(offset, limit)

        return charging_session_pb2.ChargingSessionList(total_count=self.repository.count_charging_sessions(),
                                                        charging_sessions=charging_sessions)
