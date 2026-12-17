[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-141)

[]()[]()  
# 编译报错“The type of target device does not match the device type configured by module：xxx”
 

错误描述
 
指定target设备的类型与模块配置的设备类型不匹配。
 
可能原因
 
指定target设备的类型与模块配置的设备类型不匹配。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/7-mJHeHcTQyQYWiJ7WaR_g/zh-cn_image_0000002624638532.png)
 
解决措施
 

- 确保module目录的build-profile.json5文件中targets下指定的设备类型包含所需的设备类型。

- 确保module目录下src/main/module.json5中配置的deviceTypes字段包含所需的类型。

- 检查hvigorfile.ts或[Hvigor脚本文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section810245135914)是否包含任何可能更改模块deviceTypes设置的代码。
