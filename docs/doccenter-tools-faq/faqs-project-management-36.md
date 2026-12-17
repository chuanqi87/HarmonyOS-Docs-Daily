[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-36)

[]()[]()  
# 提交版本提示存在Beta版本API
 

[]()[]()
#### 问题现象

DevEco Studio运行过程中SDK报错或者提交预审时提示使用Beta版本API。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/EU0AzvjfTLisjSBpXeqRrA/zh-cn_image_0000002628567978.png)
 
 
[]()[]()
#### 解决方案


- 通过界面菜单选择“Help>About HarmonyOS SDK”查询当前SDK版本，若版本超期，请更新DevEco Studio提升SDK版本。

- HarmonyOS应用需要将工程级build-profile.json5文件里的"[runtimeOS](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section45865492619)"字段配置为"HarmonyOS"。

- 点击Help=>Check for Updates查看IDE版本检查，确定版本不是Beta版本的IDE。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/tgNoJig3RjWrxWnGvSbAOw/zh-cn_image_0000002658927299.png)
 

- 在手机的设置=>关于手机中检查SDK版本，保证SDK版本和手机版本统一，可以升级手机系统或使用手机系统对应版本的IDE。

- 请确认当前使用的开发工具为Beta版本，需使用官网发布的Release版本。
