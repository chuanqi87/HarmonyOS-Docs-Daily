[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-164)

[]()[]()  
# 编译报错“The metadata field in FormExtensionAbility cannot be left blank or as an empty array”
 

错误描述
 
FormExtensionAbility中的metadata字段必须非空且不为数组。
 
可能原因
 
在module.json5文件中，当ExtensionAbility的type为form时，metadata字段可以是空对象或空数组。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/04l_4732RXyXNmWfK868UQ/zh-cn_image_0000002654837959.png)
 
解决措施
 
在module.json5中type为form的ExtensionAbility中配置metadata字段，具体配置方式参考[配置ArkTS卡片的配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-configuration)。
