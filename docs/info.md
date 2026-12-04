## How it works

This project implements a 1-bit combinational full adder
using Verilog HDL and the SKY130 process technology.

The circuit adds three single-bit inputs: A, B, and
carry-in (Cin). It produces two outputs: Sum and
carry-out (Cout).

The Boolean equations are:

- Sum = A XOR B XOR Cin
- Cout = (A AND B) OR (Cin AND (A XOR B))

The circuit does not require a clock or reset because
it is entirely combinational.

## How to test

Apply all eight possible input combinations and verify
that the Sum and Cout outputs match the truth table.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 |  0  |  0  |  0   |
| 0 | 0 |  1  |  1  |  0   |
| 0 | 1 |  0  |  1  |  0   |
| 0 | 1 |  1  |  0  |  1   |
| 1 | 0 |  0  |  1  |  0   |
| 1 | 0 |  1  |  0  |  1   |
| 1 | 1 |  0  |  0  |  1   |
| 1 | 1 |  1  |  1  |  1   |

## External hardware

None required.

## Pinout

| Pin | Signal | Function |
|-----|--------|----------|
| ui[0] | A | First operand |
| ui[1] | B | Second operand |
| ui[2] | Cin | Carry input |
| uo[0] | Sum | Sum output |
| uo[1] | Cout | Carry output |
All remaining dedicated outputs are assigned to zero.
The bidirectional pins are unused.
