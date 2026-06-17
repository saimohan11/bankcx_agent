from tools.customer_tool import CustomerTool

tool = CustomerTool()

print(tool.get_customer("1002"))
print(tool.get_customer(1002))