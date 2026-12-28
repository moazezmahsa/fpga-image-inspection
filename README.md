# FPGA image inspection

A small visual inspection system in VHDL: it finds edges in a camera picture
and decides whether a part is OK or NOK. It runs entirely in simulation.

![Five parts on top, their detected edges below](docs/images/parts.png)

From left to right: good part, missing hole, scratch, chipped edge, shifted hole.

## Status

- [x] Specification and Python reference model
- [ ] VHDL: async FIFO, Sobel filter, edge counter
- [ ] cocotb tests against the reference model, simulated with GHDL
- [ ] Results to Node-RED over OPC UA

## Run it

Python 3.12 or newer is required.

```bash
pip install -r requirements.txt
pytest
python -m model.show_counts
```

## Documents

- [Specification](docs/spec.md), including the known limits
- [AI log](docs/ai-log.md): this project is built with AI assistance, and the
  log records which proposals were wrong and how that was found
