# Specification

Status: draft v0.1. Decisions D1 to D3 are open.

## 1. Purpose

Inspect a grey-scale picture of a round part and report OK or NOK. The design
runs in simulation; no board is required.

Method: detect edges with a Sobel filter, count the edge pixels of the frame,
and compare the count with two limits.

## 2. Data flow

```text
camera clock |              processing clock
             |
pixels ---> async FIFO ---> Sobel 3x3 + threshold ---> edge counter ---> OK / NOK
             |              (two line buffers)          (limits)
```

`model/inspection.py` is the reference. The VHDL result must match it exactly.

## 3. Open decisions (owner: Mahsa)

| ID | Question | Proposal | Decision and reason |
|----|----------|----------|---------------------|
| D1 | One reset, or one per clock domain? | One `aresetn`, released synchronously in each domain | TODO |
| D2 | Which edge-count limits? | 430 to 452. A shifted hole then passes as OK (section 7). Accept this in v1, or add a second measurement? | TODO |
| D3 | What happens to a frame with a wrong line length or line count? | Report NOK with an error flag, then recover at the next start of frame | TODO |

## 4. Interfaces

Generics: `IMG_WIDTH` (64), `IMG_HEIGHT` (64), `EDGE_THRESHOLD` (128),
`EDGE_MIN` (430), `EDGE_MAX` (452), `FIFO_ADDR_WIDTH` (4, so 16 words).

| Port | Dir | Width | Clock | Meaning |
|------|-----|-------|-------|---------|
| `aresetn` | in | 1 | async | reset, active low |
| `s_axis_aclk` | in | 1 | - | camera clock |
| `s_axis_tdata` | in | 8 | camera | one grey pixel |
| `s_axis_tuser` | in | 1 | camera | first pixel of a frame |
| `s_axis_tlast` | in | 1 | camera | last pixel of a line |
| `s_axis_tvalid` / `s_axis_tready` | in / out | 1 | camera | handshake |
| `clk` | in | 1 | - | processing clock |
| `result_valid` | out | 1 | processing | high for one cycle per frame |
| `result_ok` | out | 1 | processing | 1 = OK, 0 = NOK |
| `result_error` | out | 1 | processing | 1 = malformed frame |
| `result_count` | out | 16 | processing | number of edge pixels |

## 5. Algorithm

- Edge strength is `|Gx| + |Gy|` with the standard 3x3 Sobel kernels.
- A pixel is an edge if its strength is greater than `EDGE_THRESHOLD`.
- The outer one-pixel border is never an edge.
- The part is OK if `EDGE_MIN <= count <= EDGE_MAX`.

## 6. Requirements

| ID | Requirement | Checked by |
|----|-------------|------------|
| R1 | `result_count` equals the reference model for every test picture. | cocotb |
| R2 | Good parts give OK. Missing hole, scratch and chipped edge give NOK. | model test, cocotb |
| R3 | Pauses in TVALID do not change the result. | cocotb |
| R4 | No pixel is lost, repeated or reordered when the FIFO is full. | cocotb |
| R5 | Results are correct with camera clock slower than, faster than and close to `clk`. | cocotb |
| R6 | Frames sent back to back do not influence each other. | cocotb |
| R7 | A malformed frame is handled as decided in D3. | cocotb |
| R8 | Only Gray-coded pointers and the reset cross clock domains, through synchronizers. | code review |

## 7. Known limits

- **Shifted hole:** moving the hole does not change the number of edge pixels,
  so this defect is not detected.
- The pictures are synthetic. The limits do not transfer to a real camera.
- The design can stall its source with TREADY. A real camera cannot wait, so it
  would need a deep enough FIFO and an overflow flag.
- RTL simulation does not model metastability. R8 therefore needs a review.
