[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-157)

[]()[]()  
# 编译报错“Unrecognized archive format in parameterFile”
 

错误描述
 
parameterFile中包含无法识别的格式。
 
可能原因
 
使用parameterFile参数化配置的本地依赖既不是目录，也不是.har或.tgz文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/otmjiA11QUi1tJ8Z44VEFQ/zh-cn_image_0000002624478638.png)
 
解决措施
 
将本地依赖修改为模块目录或模块编译后的har/tgz文件。
