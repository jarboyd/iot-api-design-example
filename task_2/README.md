# Task 2: Verteiltes Lademanagement für E-Ladeinfrastruktur mit gRPC und Protocol Buffers

## Konfiguration

| Service                  | Port  | Modul (wo der Port definiert wird)|
|--------------------------|-------|--------------------------------------------|
| `MeteringService`        | 50054 | `metering.metering_server`                 |
| `TariffService`          | 50053 | `tariff.tariff_server`                     |
| `ChargePointService`     | 50052 | `charge_point.charge_point_server`         |
| `ChargingSessionService` | 50051 | `charging_session.charging_session_server` |


## gRPC-Code generieren
Nach jeder Änderung an einer `.proto`-Datei:

```bash
./build.sh
```

## Ausführung
### Services starten

Alle Befehle werden im Verzeichnis `task_2` ausgeführt.

```bash
python -m charge_point.charge_point_server

python -m charging_session.charging_session_server

python -m tariff.tariff_server

python -m metering.metering_server
```

### Consumer ausführen

```bash
python -m charging_session.consumer
```
