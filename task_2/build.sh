python -m grpc_tools.protoc -I . --python_out=. --grpc_python_out=. --pyi_out=. \
  charge_point/charge_point.proto \
  charging_session/charging_session.proto \
  tariff/tariff.proto \
  metering/metering.proto