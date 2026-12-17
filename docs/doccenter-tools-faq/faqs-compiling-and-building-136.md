[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-136)

[]()[]()  
# 编译报错“The required attribute: module-name is missing”
 

错误描述
 
缺少必需属性：module-name。
 
可能原因
 

- build-profile.json5 文件中缺少模块名称。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/PQQ5vkrkQwCrymkB6FgySA/zh-cn_image_0000002624478618.png)
 

- 在hvigorconfig.ts中动态添加模块时未设置模块名。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/txWWzQ8ATsG-6zeXuTxUxg/zh-cn_image_0000002654797977.png)
 
解决措施
 

- 进入项目根目录下的build-profile.json5文件，确保module下有非空的name字段。

- 进入项目根目录下的hvigorconfig.ts文件，确保includeNode方法的参数name字段存在且非空。

 
参考链接
 
[Hvigor脚本文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section810245135914)
