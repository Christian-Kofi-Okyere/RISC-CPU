# RISC Machine

This repository contains a small educational VHDL CPU and supporting components (ALU, memories, ROM), example memory image files (MIFs), a MIF generator utility, and testbenches used for simulation. The project was developed as part of a computer architecture/course assignment and is intended to be used for study, simulation, and FPGA-targeted experimentation.

## Quick summary

- Language: VHDL
- Primary components: `cpu.vhd`, `alu.vhd`, `ProgramROM.vhd`, `DataRAM.vhd`
- Memory initializations: `.mif` files in the repository (used to pre-load ROM/RAM)
- Utility: `mifGenerator.py` (generates MIF files from simple data arrays)
- Simulation/testbench: `alutestbench.vhd`

## Repository layout (key files)

- `cpu.vhd` — Top-level CPU implementation (fetch/decode/execute loop, register file, control flow)
- `alu.vhd` — Arithmetic Logic Unit implementation (ALU operations used by the CPU)
- `ProgramROM.vhd` — Read-only memory module used to hold program code (initializable with a MIF file)
- `DataRAM.vhd` — Data memory (RAM) module (initializable with a MIF file)
- `alutestbench.vhd` — ALU testbench (simulation harness for verifying ALU operations)
- `mifGenerator.py` — Simple Python utility to generate MIF files (binary/hex/decimal inputs)
- `*.mif` — Several memory initialization files present (examples and test programs):
  - `fibonacci.mif`
  - `program.mif`
  - `testcall.mif`
  - `testpush.mif`
  - `memory_data.mif`, `hex_memory_data.mif`, `binary_memory_data.mif`
- `memory_data.mif`, `hex_memory_data.mif`, `binary_memory_data.mif` — example outputs produced by the included `mifGenerator.py` script

(If other supporting files are present, they are small helpers or generated output used during labs.)

## Design overview

This project implements a small processor datapath and control logic in VHDL with a separate ALU component. Memory initialization files (.mif) are provided to load example programs or test vectors into the ROM/RAM used by the design. The design is intentionally simple to facilitate teaching: it focuses on core fetch-decode-execute behavior, register access, and the ALU instruction set used in the course.

Core ideas:
- The ALU performs the basic arithmetic and logical operations; `alutestbench.vhd` exercises those operations.
- `ProgramROM.vhd` is expected to be initialized with a `.mif` file (common in Quartus/FPGA flows) or driven with an initial contents file for simulation.
- `DataRAM.vhd` holds runtime data and can also be initialized for deterministic test runs.

## Generating MIF files

The repository includes `mifGenerator.py`, a tiny utility class that shows how different data representations (decimal / hexadecimal / binary) are converted to fixed-width binary lines and written into a MIF. Running the script as-is produces three example MIF outputs in the repository root.

To run the generator (macOS / Linux / Windows with Python 3 installed):

```bash
# run with the Python 3 interpreter
python3 mifGenerator.py
```

This will create the example files referenced in the repo (`memory_data.mif`, `hex_memory_data.mif`, `binary_memory_data.mif`). You can adapt the script or import the `mifGenerator` class in another Python script to generate MIFs from your own data arrays.

Notes on the script:
- The class constructor is `mifGenerator(input_data, data_type, data_width, output_file_name)`.
- Supported `data_type` values are: `decimal`, `hexadecimal`, and `binary`.
- `data_width` specifies the width (in bits) of each data word that will be written to the MIF.

## Simulation (recommended: GHDL)

You can simulate the VHDL sources with GHDL, an open-source VHDL simulator. The commands below assume you are in the project root directory and have GHDL installed.

```bash
# 1) Analyze all VHDL sources
ghdl -a *.vhd

# 2) Elaborate the testbench entity (replace <tb_entity> with the testbench's entity name)
# Example: if the testbench entity is named `alutestbench_tb`, use that name.
ghdl -e <tb_entity>

# 3) Run the testbench and generate a VCD waveform if desired
ghdl -r <tb_entity> --vcd=out.vcd

# Open the VCD file in a waveform viewer (e.g., gtkwave)
gtkwave out.vcd &
```

If you are unsure of the testbench entity name, open the `alutestbench.vhd` file and look for the `entity` declaration. Replace `<tb_entity>` in the commands above with that exact name.

Alternatively, ModelSim/Questa/QuestaSim or other commercial simulators can be used: add all VHDL files to the project/work library, compile, and run the appropriate testbench.

## Using the MIF files in an FPGA flow (Quartus / Intel)

- In Quartus, create a ROM or RAM IP and point its initialization file to one of the `.mif` files in this repo.
- Ensure the MIF `WIDTH` and `DEPTH` match your memory instance parameters.
- The `mifGenerator.py` file produces MIF files with DEPTH = 256 by default — you can adjust the generator if you need a different memory size.

## Running tests / testbenches

- `alutestbench.vhd` is provided to exercise the ALU operations — inspect the entity name, compile all sources, elaborate that testbench entity, and run it.
- The other `.mif` files such as `fibonacci.mif` and `program.mif` are example programs that can be loaded into `ProgramROM.vhd` for end-to-end CPU testing.

## Development notes & suggestions

- The VHDL style in this project is compatible with common synthesis tools, but small adjustments may be required depending on your target FPGA and toolchain.
- If you plan to synthesize to real hardware, add a clear top-level wrapper matching your board’s pinout and clock/reset sources; remove testbench code from synthesis flows.
- Consider adding an automated CI step that runs GHDL to sanity-check regressions on commits.

## Troubleshooting

- If a simulation fails during elaboration, confirm that all `entity` names are unique and that library/architecture declarations are correct.
- If a MIF-based memory doesn't initialize in Quartus, ensure the ROM/RAM instance points to the correct MIF and the ADDRESS/DATA widths match.

## Contributing

Feel free to open issues or PRs. Helpful contributions include:
- Additional testbenches (edge cases, more instructions)
- Improvements to `mifGenerator.py` (CLI, arguments, variable depth)
- Documentation: annotated waveform examples or step-by-step simulation guides