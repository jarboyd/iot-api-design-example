
import grpc
from charge_point import charge_point_pb2
from charge_point import charge_point_pb2_grpc


def main():

    print("1 - Get charge point")
    print("2 - Reserve charge point")
    print("3 - Occupy charge point")
    print("4 - Release charge point")

    operation = input("Select operation: ")
    charge_point_id = input("Enter charge point ID: ")

    with grpc.insecure_channel("localhost:50052") as channel:

        stub = charge_point_pb2_grpc.ChargePointServiceStub(channel)

        try:
            if operation == "1":

                request = charge_point_pb2.GetChargePointRequest(
                    charge_point_id=charge_point_id
                )

                response = stub.GetChargePoint(request, timeout=5)
                print(response)

            elif operation == "2":

                session_id = input("Enter session ID: ")

                request = charge_point_pb2.ReserveChargePointRequest(
                    charge_point_id=charge_point_id,
                    session_id=session_id
                )

                response = stub.ReserveChargePoint(
                    request,
                    timeout=5,
                    metadata=(("x-correlation-id", "test-001"),)
                )
                print(response)

            elif operation == "3":

                session_id = input("Enter session ID: ")

                request = charge_point_pb2.OccupyChargePointRequest(
                    charge_point_id=charge_point_id,
                    session_id=session_id
                )

                response = stub.OccupyChargePoint(
                    request,
                    timeout=5
                )

                print(response)

            elif operation == "4":

                session_id = input("Enter session ID: ")

                request = charge_point_pb2.ReleaseChargePointRequest(
                    charge_point_id=charge_point_id,
                    session_id=session_id
                )

                response = stub.ReleaseChargePoint(
                    request,
                    timeout=5
                )

                print(response)

            else:
                print("Invalid operation.")

        except grpc.RpcError as e:

            if e.code() == grpc.StatusCode.NOT_FOUND:
                print("Charge point does not exist.")

            elif e.code() == grpc.StatusCode.FAILED_PRECONDITION:
                print("Charge point operation failed.")

            elif e.code() == grpc.StatusCode.INVALID_ARGUMENT:
                print("Invalid request.")

            elif e.code() == grpc.StatusCode.UNAVAILABLE:
                print("Charge point service is unavailable.")

            elif e.code() == grpc.StatusCode.DEADLINE_EXCEEDED:
                print("Request timed out.")

            else:
                raise

            print("Error:", e.code())
            print("Details:", e.details())


if __name__ == "__main__":
    main()
