**AutoSoC Builder** is an end-to-end automation framework designed to accelerate the digital IC design and verification process. By leveraging Python and template rendering engines, this tool bridges the gap between high-level architectural specifications (like Excel spreadsheets) and low-level RTL integration and UVM verification environments. 

It eliminates repetitive, error-prone manual coding, allowing IC design and verification engineers to focus on core logic and advanced test scenarios.

## ✨ Key Features

*   **🔌 Automated RTL Integration:** Parses sub-module port lists and automatically generates top-level wrappers and module connections based on standard naming conventions.
*   **📝 UVM RAL Generation:** Reads register specifications from Excel (XLSX) and automatically generates error-free SystemVerilog UVM Register Abstraction Layer (RAL) models.
*   **🏗️ Testbench Auto-Generation:** Instantly generates complete UVM verification environment skeletons, including Agents, Environments, Scoreboards, and Sequences.
*   **🧪 Base Testcase Creation:** Automatically outputs foundational test cases (e.g., hardware reset tests, bit-bash tests) perfectly aligned with the generated register model.

## 🛠️ Architecture & Tech Stack

This framework strictly separates data parsing from code generation to ensure maximum flexibility and scalability:

*   **Frontend Parser:** Utilizes `pandas` and `openpyxl` to parse Excel specifications and Verilog regular expressions to extract module ports.
*   **Data Structure:** Converts all parsed rules and specs into intermediate dictionary/JSON formats for consistency.
*   **Backend Generator:** Employs the `Jinja2` templating engine to render highly customizable SystemVerilog (`.sv`) and Verilog (`.v`) code.

## 🎯 Target Audience

*   **Digital IC Verification Engineers:** To rapidly set up UVM testbenches and RAL models without boilerplate coding.
*   **Digital IC Design Engineers:** To streamline top-level integration and auto-instantiation of complex sub-modules.
* 
auto_soc_builder/
├── input/
│   ├── regs_config.xlsx    
│   └── sub_modules/        
├── scripts/
│   ├── excel_parser.py      
│   ├── verilog_parser.py    
│   └── generator.py         
├── templates/               
│   ├── reg_model.sv.j2      
│   ├── uvm_agent.sv.j2      
│   └── top_wrapper.v.j2   
├── output/                  
└── main.py             
