class mifGenerator:
    """ 
    A class to generate Memory Initialization Files (MIF) for given input data.
    """

    # Constants for Memory Initialization File (MIF) format
    MEMORY_DEPTH = 256

    def __init__(self, input_data, data_type, data_width, output_file_name):
        """
        Initialize the MIF generator with input data, data type, data width, and output file name.
        """
        self.input_data = input_data
        self.data_type = data_type
        self.data_width = data_width
        self.output_file_name = output_file_name
        print(f"Initialized mifGenerator with data type {self.data_type} and data width {self.data_width}")

    def convert_to_binary(self, data):
        """
        Convert input data to binary format based on the specified data type.
        """
        if self.data_type == "decimal":
            binary_data = format(data, f'0{self.data_width}b')
        elif self.data_type == "hexadecimal":
            binary_data = format(int(data, 16), f'0{self.data_width}b')
        elif self.data_type == "binary":
            binary_data = format(int(data, 2), f'0{self.data_width}b')
        else:
            raise ValueError("Data type not supported.")

        print(f"Converted {data} ({self.data_type}) to binary: {binary_data}")
        return binary_data

    def generate_memory_initialization_file(self):
        """
        Generate a Memory Initialization File (MIF) from the input data.
        """
        print(f"Generating MIF file: {self.output_file_name}")

        mif_header = f"DEPTH = {self.MEMORY_DEPTH};\nWIDTH = {self.data_width};\nADDRESS_RADIX = HEX;\nDATA_RADIX = BIN;\nCONTENT\nBEGIN\n"
        mif_content = []

        try:
            for i, data in enumerate(self.input_data):
                address_hex = f"{i:02X}"
                data_binary = self.convert_to_binary(data)
                mif_content.append(f"{address_hex} : {data_binary};\n")

            mif_footer = "END\n"

            with open(self.output_file_name, "w") as mif_file:
                mif_file.write(mif_header)
                mif_file.write(''.join(mif_content))
                mif_file.write(mif_footer)
            print(f"MIF file '{self.output_file_name}' generated successfully.")
        except Exception as e:
            print(f"An error occurred while generating MIF file: {e}")

if __name__ == "__main__":
    # Test cases with different data, data types, and output filenames
    test_data = [
        [100, 50, 25, 75, 200, 0],
        ["2A", "1E", "3F", "5D", "A0", "7B"],
        ["110110", "001011", "111100", "010101"]
    ]

    data_types = ["decimal", "hexadecimal", "binary"]
    output_files = ["memory_data.mif", "hex_memory_data.mif", "binary_memory_data.mif"]

    # Generate MIF files for each test case
    for i in range(len(test_data)):
        print(f"\nStarting test case {i + 1}")
        mif_generator = mifGenerator(test_data[i], data_types[i], 6, output_files[i])
        mif_generator.generate_memory_initialization_file()
