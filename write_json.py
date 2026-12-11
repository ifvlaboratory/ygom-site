import json

config = {
    "versionname" : "3.14.0fix2",
    "update_time" : "2026年12月",
    "download_link" : [
        "https://files.ygom.top/files/YGOMobile_3.14.0fix2.Apk"
    ],
    # 增量升级包（可选）：每条是 YGOMobile_<旧版本>_to_<本版本>.ymp 的完整地址。
    # 客户端按文件名里的旧版本与手机当前 versionName 比对，一致才走增量，否则下完整包；
    # 提供了哪几个历史版本的 ymp 就列几条，例如：
    #     "https://files.ygom.top/files/YGOMobile_3.14.0fix1_to_3.14.0fix2.ymp",
    #     "https://files.ygom.top/files/YGOMobile_3.14.0_to_3.14.0fix2.ymp",
    "ymp_link" : [],
	"pre_release_code" : {}
}

pre_release_code = """
100274001	91448779
100274002	27937428
100274003	54331123
100274004	90726122
100274005	26114830
100274201	91660361
100274027	28069066
100274028	54453775
"""

for i in pre_release_code.split('\n'):
    if len(i) == 0:
        continue
    code = i.split()
    config["pre_release_code"][code[0]] = code[1]

path = './site/ver_code.json'
with open(path, 'w', encoding = 'utf-8') as f :
	json.dump(config, f, indent = 4, ensure_ascii=False)