from charge_point import charge_point_pb2
import threading

class ChargePointRepository:

    def __init__(self):

        self._lock = threading.Lock()

        #Testdaten
        self._charge_points = {
            "CP-001": {
                "status": charge_point_pb2.CHARGE_POINT_STATUS_AVAILABLE,
                "location": "Wolfenbuettel",
                "max_power_w": 22000,
                "current_session_id": ""
            },
            "CP-002": {
                "status": charge_point_pb2.CHARGE_POINT_STATUS_AVAILABLE,
                "location": "Braunschweig",
                "max_power_w": 50000,
                "current_session_id": ""
            },
            "CP-003": {
                "status": charge_point_pb2.CHARGE_POINT_STATUS_OCCUPIED,
                "location": "Wolfsburg",
                "max_power_w": 150000,
                "current_session_id": "CS-a1b2"
            },
            "CP-004": {
                "status": charge_point_pb2.CHARGE_POINT_STATUS_OUT_OF_SERVICE,
                "location": "Goslar",
                "max_power_w": 11000,
                "current_session_id": ""
            }
        }

    def get_charge_point(self, charge_point_id: str) -> dict | None:

        with self._lock:

            charge_point = self._charge_points.get(charge_point_id)

            if charge_point is None:
                return None

            return charge_point.copy()


    def reserve_charge_point(self, charge_point_id: str, session_id: str) -> dict:

        with self._lock:

            charge_point = self._charge_points.get(charge_point_id)

            if charge_point is None:
                raise KeyError("Charge point not found")

            if charge_point["status"] != charge_point_pb2.CHARGE_POINT_STATUS_AVAILABLE:
                raise ValueError("Charge point is not available")

            charge_point["status"] = (
                charge_point_pb2.CHARGE_POINT_STATUS_RESERVED
            )

            charge_point["current_session_id"] = session_id

            return charge_point.copy()

    
    def occupy_charge_point(self, charge_point_id: str, session_id: str) -> dict:

        with self._lock:

            charge_point = self._charge_points.get(charge_point_id)

            if charge_point is None:
                raise KeyError("Charge point not found")

            if charge_point["status"] != charge_point_pb2.CHARGE_POINT_STATUS_RESERVED:
                raise ValueError("Charge point is not reserved")

            if charge_point["current_session_id"] != session_id:
                raise ValueError("Charge point is reserved for another session")

            charge_point["status"] = (
                charge_point_pb2.CHARGE_POINT_STATUS_OCCUPIED
            )

            return charge_point.copy()

    
    def release_charge_point(self, charge_point_id: str, session_id: str) -> dict:

        with self._lock:

            charge_point = self._charge_points.get(charge_point_id)

            if charge_point is None:
                raise KeyError("Charge point not found")

            if charge_point["status"] not in (
                charge_point_pb2.CHARGE_POINT_STATUS_RESERVED,
                charge_point_pb2.CHARGE_POINT_STATUS_OCCUPIED
            ):
                raise ValueError("Charge point is not reserved or occupied")

            if charge_point["current_session_id"] != session_id:
                raise ValueError("Charge point belongs to another session")

            charge_point["status"] = (
                charge_point_pb2.CHARGE_POINT_STATUS_AVAILABLE
            )

            charge_point["current_session_id"] = ""

            return charge_point.copy()


