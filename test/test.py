# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Starting full adder test")

    # Initialize clock (100 kHz)
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # Initialize Tiny Tapeout interface
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    # A, B, Cin, expected Sum, expected Cout
    test_cases = [
        (0, 0, 0, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 1, 0, 1, 0),
        (0, 1, 1, 0, 1),
        (1, 0, 0, 1, 0),
        (1, 0, 1, 0, 1),
        (1, 1, 0, 0, 1),
        (1, 1, 1, 1, 1),
    ]

    for A, B, Cin, Sum, Cout in test_cases:

        # Apply inputs
        dut.ui_in.value = A | (B << 1) | (Cin << 2)

        # Allow outputs to settle
        await ClockCycles(dut.clk, 25)

        # Expected output
        expected = Sum | (Cout << 1)
        actual = int(dut.uo_out.value)

        # Verify output
        assert actual == expected, (
            f"Failed: A={A}, B={B}, Cin={Cin}"
        )

        dut._log.info(
            f"PASS: A={A}, B={B}, Cin={Cin}, "
            f"Sum={Sum}, Cout={Cout}"
        )

    dut._log.info("All 8 full adder test cases passed")
