from scripts.excel_parser import parse_register_excel
from scripts.generator import CodeGenerator

def main():
    print("🚀 Starting Auto SoC Builder...")
    
    # 1. 解析寄存器表
    excel_path = "./input/regs_config.xlsx"
    print(f"Parsing Excel: {excel_path}")
    # 注意：运行此代码前，需要有一个真实的Excel文件
    # ral_data = parse_register_excel(excel_path)
    
    # 作为一个演示，我们mock一组解析出来的数据：
    mock_ral_data = {
        "registers": [
            {
                "name": "CTRL_REG", "offset": "0x00",
                "fields": [
                    {"name": "EN", "access": "RW", "reset": "0"},
                    {"name": "MODE", "access": "RW", "reset": "1"}
                ]
            }
        ]
    }
    
    # 2. 初始化生成器
    gen = CodeGenerator(template_dir="./templates")
    
    # 3. 生成 UVM 寄存器模型
    gen.generate_file(
        template_name="reg_model.sv.j2",
        data_dict=mock_ral_data,
        output_path="./output/uvm_ral_model.sv"
    )
    
    print("🎉 All tasks completed!")

if __name__ == "__main__":
    main()