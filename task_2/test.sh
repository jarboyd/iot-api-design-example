#!/usr/bin/env bash
set -euo pipefail

SESSION_NAME="${1:-metering}"
WORKDIR="$PWD"
VENV_CMD="source .venv/bin/activate"

# Create session and first window (pane 0)
tmux new-session -d -s "$SESSION_NAME" -c "$WORKDIR"

# Split into 4 panes (0, 1, 2, 3) and apply a tiled grid
tmux split-window -t "$SESSION_NAME:0" -c "$WORKDIR"
tmux split-window -t "$SESSION_NAME:0" -c "$WORKDIR"
tmux split-window -t "$SESSION_NAME:0" -c "$WORKDIR"
tmux select-layout -t "$SESSION_NAME:0" tiled

# Start the 4 services in window 0
tmux send-keys -t "$SESSION_NAME:0.0" "$VENV_CMD && python -m metering.metering_server" C-m
tmux send-keys -t "$SESSION_NAME:0.1" "$VENV_CMD && python -m tariff.tariff_server" C-m
tmux send-keys -t "$SESSION_NAME:0.2" "$VENV_CMD && python -m charging_session.charging_session_server" C-m
tmux send-keys -t "$SESSION_NAME:0.3" "$VENV_CMD && python -m charge_point.charge_point_server" C-m

# Second window: left pane runs demo_charger, right pane sources venv and prefills demo_car
tmux new-window -t "$SESSION_NAME" -c "$WORKDIR"
tmux send-keys -t "$SESSION_NAME:1.0" "$VENV_CMD" C-m "python -m client.demo_charger"

tmux split-window -h -t "$SESSION_NAME:1.0" -c "$WORKDIR"
tmux send-keys -t "$SESSION_NAME:1.1" "$VENV_CMD" C-m "python -m client.demo_car"

# Select the first window and attach
tmux select-window -t "$SESSION_NAME:0"
exec tmux attach-session -t "$SESSION_NAME"
