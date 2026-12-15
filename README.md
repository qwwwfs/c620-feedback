# C620 Feedback

Inspect recorded motor feedback without opening a CAN socket. The decoder reads one eight-byte hexadecimal payload per line for a single motor.

## Run

Python 3.10+ with the standard library. Try the synthetic wraparound example.

```bash
python3 decode.py < example.hex
python3 -m unittest
```

The encoder moves from 8190 to 2. The relative position advances four ticks.

## Data contract

Remove CAN IDs and timestamps first. Bytes 0–1 hold the unsigned encoder count, 2–3 signed rotor RPM, 4–5 signed raw current and 6 temperature in °C. Multibyte fields are big-endian. The final byte is ignored.

Relative position starts at zero and accumulates the shortest signed change modulo 8192. Motion of half a revolution or more between samples is ambiguous. Missing frames can therefore invalidate the reconstructed position.

## M3508 telemetry workflow

For a recorded session, isolate a single motor and keep samples in acquisition order. Compare the unwrapped encoder trace with the sign of the recorded RPM. A discontinuity at the encoder boundary is a useful check before plotting telemetry in VOFA+. The example exercises the boundary case with synthetic data. Live control, board firmware and VOFA+ transport are outside this decoder.

## Check the sample output

The second row crosses zero in the forward direction. The last column tracks displacement from the first sample, in encoder ticks.

~~~csv
ticks,rpm,current_raw,temp_c,relative_ticks
8190,12,-16,33,0
2,11,-14,33,4
~~~
