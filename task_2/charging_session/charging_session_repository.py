from charging_session import charging_session_pb2

class ChargingSessionRepository:

    def __init__(self):
        self._charging_sessions = {
            "CS-a1b2": charging_session_pb2.ChargingSession(
                session_id="CS-a1b2",
                charging_state=charging_session_pb2.CHARGING_SESSION_STATE_CHARGING,
                tariff=charging_session_pb2.Tariff(
                    tariff_id="T-4711",
                    price_per_kwh_in_cents=38
                ),
                charged_kwh_count=30
            )
        }

    def get_charging_session(self, session_id: str) -> charging_session_pb2.ChargingSession | None:
        return self._charging_sessions.get(session_id)

    def add_charging_session(self, charging_session: charging_session_pb2.ChargingSession) -> None:
        self._charging_sessions[charging_session.session_id] = charging_session

    def list_charging_sessions(self, offset: int, limit: int) -> list[charging_session_pb2.ChargingSession]:
        return list(self._charging_sessions.values())[offset:offset+limit]

    def count_charging_sessions(self) -> int:
        return len(self._charging_sessions)
