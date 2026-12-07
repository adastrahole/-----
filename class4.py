materials = {
    "R01": ["Python", "字符串", "基础"],
    "R02": ["Python", "字典", "进阶"],
    "R03": ["Python", "字典", "基础"],
    "R04": ["Excel", "图表", "基础"],
    "R05": ["Python", "图表", "进阶"],
    "R06": ["Python", "列表", "基础"],
    "R07": ["Python", "集合", "基础"],
    "R08": ["Python", "字符串", "进阶"],
    "R09": ["Excel", "公式", "基础"],
    "R10": ["Python", "图表", "基础"],
    "R11": ["Python", "文件", "进阶"],
    "R12": ["Excel", "数据清洗", "进阶"],
    "R13": ["Python", "字典", "统计", "进阶"],
    "R14": ["Python", "图表", "统计", "进阶"],
    "R15": ["Excel", "图表", "统计", "基础"],
    "R16": ["Python", "列表", "排序", "进阶"],
    "R17": ["Excel", "公式", "统计", "进阶"],
    "R18": ["Python", "集合", "去重", "进阶"],
    "R19": ["Python", "文件", "CSV", "基础"],
    "R20": ["Excel", "CSV", "数据清洗", "基础"],
    "R21": ["Python", "Excel", "图表", "进阶"],
    "R22": ["Python", "字符串", "数据清洗", "基础"],
    "R23": ["Python", "字典", "文件", "进阶"],
    "R24": ["Python", "Excel", "数据清洗", "进阶"],
}
sigma={}
for i,j in materials.items():
    sigma[i] = {i}
    sigma[i].update(j)
inquire = input("请输入关键词，用空格隔开：")
tag = inquire.split()
output = set()
result = 0
for i in tag:
    ans = [k for k,v in sigma.items() if i in v]
    if result ==0:
        output.update(ans)
        result = 1
    else:
        output &= set(ans)

if len(output) == 0:
    print("no result")
else:
    print(" 找到的结果",",".join(output))
